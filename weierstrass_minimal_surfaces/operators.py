# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Costantino Vita ("Drakan")
"""Operators (generate, morph animation, export/import of the parameters as JSON, presets)."""

import json
import os
import numpy as np
import bpy
from bpy.props import (EnumProperty, StringProperty)
from bpy_extras.io_utils import ExportHelper, ImportHelper
from .blender_utils import (action_fcurves, fill_mesh, live_update, read_params,
    set_material, signature, sync_thickness)
from .builder import build, domain_phi
from .catalog import FREE_PRESETS, PRESETS, PRESET_RESET, SURFACES, SURF_DESC
from .i18n import tr, tr_rpt


class WEI_OT_generate(bpy.types.Operator):
    bl_idname = "wei.generate"
    bl_label = "Generate"
    bl_description = "Generates the selected surface as a new mesh object"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        pr = context.scene.wei_props
        p = read_params(pr)
        label = next(l for i, l, d in SURFACES if i == pr.surface)
        try:
            geo = build(p, pr.angle)
        except ValueError as e:
            pr.status = str(e)[:160]
            self.report({'WARNING'}, str(e))
            return {'CANCELLED'}
        pr.status = geo.get("warn") or ""
        mesh = bpy.data.meshes.new("Weierstrass")
        obj = bpy.data.objects.new(label.split(" (")[0].replace(" ", "_"), mesh)
        context.collection.objects.link(obj)
        fill_mesh(mesh, geo)
        set_material(mesh, pr)
        obj["wei_sig"] = signature(p)
        obj["wei_topo"] = geo["topo"]
        sync_thickness(obj, pr)
        for o in context.selected_objects:
            o.select_set(False)
        obj.select_set(True)
        context.view_layer.objects.active = obj
        pr.obj_name = obj.name
        return {'FINISHED'}


class WEI_OT_bake_morph(bpy.types.Operator):
    bl_idname = "wei.bake_morph"
    bl_label = "Create morph animation"
    bl_description = "Creates shape keys along the associate family and animates them on the timeline"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        pr = context.scene.wei_props
        obj = bpy.data.objects.get(pr.obj_name)
        if obj is None or "wei_sig" not in obj:
            self.report({'WARNING'}, tr_rpt("No surface to animate: press Generate first."))
            return {'CANCELLED'}
        p = read_params(pr)
        n = pr.morph_steps
        angles = np.linspace(pr.morph_start, pr.morph_end, n)
        try:
            dom = domain_phi(p)
            wrap = dom["always"]
            geos = [build(p, angles[0], wrap=wrap, colors=True, copies=0)]
            for a in angles[1:]:
                geos.append(build(p, a, wrap=wrap, colors=False, copies=0, keep=geos[0].get("keep")))
        except ValueError as e:
            pr.status = str(e)[:160]
            self.report({'WARNING'}, str(e))
            return {'CANCELLED'}
        mesh = obj.data
        if mesh.shape_keys is not None:
            obj.shape_key_clear()
        fill_mesh(mesh, geos[0])
        obj["wei_sig"] = signature(p)
        obj["wei_topo"] = geos[0]["topo"]
        sync_thickness(obj, pr)
        obj.shape_key_add(name="Basis", from_mix=False)
        kbs = []
        for i in range(1, n):
            kb = obj.shape_key_add(name="θ_%03d" % round(angles[i]), from_mix=False)
            kb.data.foreach_set("co", geos[i]["verts"].ravel())
            kbs.append(kb)
        f0 = context.scene.frame_current
        fr = np.linspace(f0, f0 + pr.morph_frames, n)
        for i, kb in enumerate(kbs, start=1):
            pts = [(fr[i - 1], 0.0), (fr[i], 1.0)]
            if i + 1 < n:
                pts.append((fr[i + 1], 0.0))
            for f, v in pts:
                kb.value = v
                kb.keyframe_insert("value", frame=f)
            kb.value = 0.0
        for fc in action_fcurves(mesh.shape_keys):
            for kp in fc.keyframe_points:
                kp.interpolation = 'LINEAR'
        context.scene.frame_end = max(context.scene.frame_end, int(fr[-1]))
        self.report({'INFO'}, tr_rpt("Morph created: %d steps over %d frames") % (n, pr.morph_frames))
        return {'FINISHED'}


# chiavi esportate: (proprieta', tipo). Lo schema e' comune alla serie di plug-in.
_EXPORT_KEYS = ("surface", "angle", "k", "genus", "radius", "h", "turns", "width_u", "half_v", "spread", "rho",
                "copies", "a_h", "hfrac", "tau", "periods", "tiles", "end_cut", "expr_f", "expr_g",
                "res_r", "res_phi", "target_size", "color_mode", "palette", "palette_rev", "side_a", "side_b",
                "clip", "clip_radius", "thickness")


def _addon_version():
    from . import _VERSION   # copy of bl_info["version"]: as an extension Blender removes bl_info
    return ".".join(str(x) for x in _VERSION)


def params_to_dict(pr):
    def _val(v):
        if isinstance(v, (str, bool, int)):
            return v
        if isinstance(v, float):
            return round(v, 6)
        return [round(float(x), 6) for x in v]
    d = {k: _val(getattr(pr, k)) for k in _EXPORT_KEYS}
    return {"format": "drakan-surface-params", "schema": 1, "addon": "weierstrass",
            "addon_version": _addon_version(), "params": d}


def apply_params_dict(pr, data):
    """Imposta le proprieta' da un dizionario; restituisce (n_applicati, [avvisi])."""
    if not isinstance(data, dict) or data.get("format") != "drakan-surface-params":
        raise ValueError(tr("unrecognized file (different format)"))
    if data.get("addon") != "weierstrass":
        raise ValueError(tr("the file belongs to another add-on (%s)") % data.get("addon"))
    src = data.get("params")
    if not isinstance(src, dict):
        raise ValueError(tr("file has no parameters"))
    warns, n = [], 0
    live = pr.live
    pr.live = False
    try:
        for k in _EXPORT_KEYS:     # surface per prima: le altre dipendono da essa solo nel pannello
            if k not in src:
                continue
            try:
                setattr(pr, k, src[k])
                n += 1
            except (TypeError, ValueError, OverflowError):
                warns.append(tr("%s: invalid value (%r)") % (k, src[k]))
    finally:
        pr.live = live
    return n, warns


class WEI_OT_export_params(bpy.types.Operator, ExportHelper):
    bl_idname = "wei.export_params"
    bl_label = "Export parameters"
    bl_description = "Saves the current parameters to a JSON file"
    filename_ext = ".json"
    filter_glob: StringProperty(default="*.json", options={'HIDDEN'})

    def invoke(self, context, event):
        pr = context.scene.wei_props
        self.filepath = "weierstrass_%s.json" % pr.surface.lower()
        return super().invoke(context, event)

    def execute(self, context):
        data = params_to_dict(context.scene.wei_props)
        try:
            with open(self.filepath, "w", encoding="utf-8") as fh:
                json.dump(data, fh, indent=2, ensure_ascii=False)
        except OSError as e:
            self.report({'ERROR'}, tr_rpt("Write failed: %s") % e)
            return {'CANCELLED'}
        self.report({'INFO'}, tr_rpt("Parameters saved: %s") % os.path.basename(self.filepath))
        return {'FINISHED'}


class WEI_OT_import_params(bpy.types.Operator, ImportHelper):
    bl_idname = "wei.import_params"
    bl_label = "Import parameters"
    bl_description = "Loads the parameters from a JSON file and generates the surface"
    bl_options = {'REGISTER', 'UNDO'}
    filename_ext = ".json"
    filter_glob: StringProperty(default="*.json", options={'HIDDEN'})

    def execute(self, context):
        pr = context.scene.wei_props
        try:
            with open(self.filepath, "r", encoding="utf-8") as fh:
                data = json.load(fh)
            n, warns = apply_params_dict(pr, data)
        except (OSError, ValueError) as e:   # json.JSONDecodeError e' un ValueError
            pr.status = str(e)[:160]
            self.report({'WARNING'}, tr_rpt("Import failed: %s") % e)
            return {'CANCELLED'}
        for w in warns:
            self.report({'WARNING'}, w)
        res = bpy.ops.wei.generate()
        if 'FINISHED' in res:
            self.report({'INFO'}, tr_rpt("Imported %d parameters") % n)
        return res


class WEI_OT_apply_preset(bpy.types.Operator):
    bl_idname = "wei.apply_preset"
    bl_label = "Preset gallery"
    bl_description = "Sets the parameters of a known surface and generates it"
    bl_options = {'REGISTER', 'UNDO'}
    preset: EnumProperty(items=[None if p is None else (p[0], p[1], SURF_DESC[p[2]]) for p in PRESETS])

    def execute(self, context):
        pr = context.scene.wei_props
        spec = next((p for p in PRESETS if p is not None and p[0] == self.preset), None)
        if spec is None:
            return {'CANCELLED'}
        _id, label, surface, vals = spec
        live = pr.live
        pr.live = False
        for n in PRESET_RESET:
            pr.property_unset(n)
        pr.surface = surface
        for k, v in vals.items():
            setattr(pr, k, v)
        pr.live = live
        res = bpy.ops.wei.generate()
        if 'FINISHED' in res and context.active_object is not None:
            context.active_object.name = label
            pr.obj_name = context.active_object.name
        return res


class WEI_OT_free_preset(bpy.types.Operator):
    bl_idname = "wei.free_preset"
    bl_label = "Examples"
    bl_description = "Sets f(z) and g(z) from an example"
    bl_options = {'REGISTER', 'UNDO'}
    preset: EnumProperty(items=[(k, l, d) for k, l, d, _ in FREE_PRESETS])

    def execute(self, context):
        pr = context.scene.wei_props
        for k, l, d, (f, g, r) in FREE_PRESETS:
            if k == self.preset:
                live = pr.live
                pr.live = False
                pr.expr_f, pr.expr_g, pr.radius = f, g, r
                pr.live = live
                live_update(pr, context)
        return {'FINISHED'}
