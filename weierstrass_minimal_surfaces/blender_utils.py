# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Costantino Vita ("Drakan")
"""Blender-side helpers: parameters, materials, mesh filling, Solidify thickness, live update."""

import numpy as np
import bpy
from .builder import build


def read_params(pr):
    return dict(surface=pr.surface, k=pr.k, genus=pr.genus, radius=pr.radius, h=pr.h,
                turns=pr.turns, width_u=pr.width_u, half_v=pr.half_v,
                nr=pr.res_r, nc=pr.res_phi, target=pr.target_size,
                color_mode=pr.color_mode, spread=pr.spread, rho=pr.rho,
                a_h=pr.a_h, hfrac=pr.hfrac, copies=pr.copies, end_cut=pr.end_cut,
                tau=pr.tau, periods=pr.periods, tiles=pr.tiles,
                expr_f=pr.expr_f, expr_g=pr.expr_g,
                palette=pr.palette, palette_rev=pr.palette_rev,
                clip=pr.clip, clip_radius=pr.clip_radius)


def signature(p):
    return repr(sorted(p.items()))


def _sock(coll, ident):
    return next(x for x in coll if x.identifier == ident)


def _mat_base(name):
    """Materiale a nodi con solo Principled BSDF e Material Output (ricostruito da zero)."""
    mat = bpy.data.materials.get(name)
    if mat is None:
        mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    out.location = (300, 200)
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.location = (0, 200)
    bsdf.inputs["Roughness"].default_value = 0.35
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    mat.use_backface_culling = False
    return mat, nt, bsdf


def _feeds_base_color(mat, idname):
    """Vero se un nodo `idname` e' collegato al Base Color del Principled BSDF."""
    if mat is None or not mat.use_nodes or mat.node_tree is None:
        return False
    for l in mat.node_tree.links:
        if l.to_socket.name == "Base Color" and l.to_node.bl_idname == "ShaderNodeBsdfPrincipled":
            return l.from_node.bl_idname == idname
    return False


def _material():
    """Materiale con i colori della mesh. Se esiste gia' ma e' rotto o di una versione
    precedente (colore non collegato), viene ricostruito."""
    mat = bpy.data.materials.get("WEI_Surface")
    if not _feeds_base_color(mat, "ShaderNodeVertexColor"):
        mat, nt, bsdf = _mat_base("WEI_Surface")
        col = nt.nodes.new("ShaderNodeVertexColor")
        col.layer_name = "Col"
        col.location = (-300, 200)
        nt.links.new(col.outputs["Color"], bsdf.inputs["Base Color"])
    return mat


def _material_sides():
    """Materiale 'WEI_TwoSides': colore A sul lato della normale, B sul lato opposto."""
    mat = bpy.data.materials.get("WEI_TwoSides")
    if not _feeds_base_color(mat, "ShaderNodeMix"):
        mat, nt, bsdf = _mat_base("WEI_TwoSides")
        geo = nt.nodes.new("ShaderNodeNewGeometry")
        geo.location = (-560, 200)
        mix = nt.nodes.new("ShaderNodeMix")
        mix.data_type = 'RGBA'
        mix.name = "WEI_Sides"
        mix.location = (-300, 200)
        nt.links.new(geo.outputs["Backfacing"], _sock(mix.inputs, "Factor_Float"))
        nt.links.new(_sock(mix.outputs, "Result_Color"), bsdf.inputs["Base Color"])
    return mat


def _sync_sides(pr):
    mat = bpy.data.materials.get("WEI_TwoSides")
    node = mat.node_tree.nodes.get("WEI_Sides") if mat is not None and mat.node_tree else None
    if node is not None:
        _sock(node.inputs, "A_Color").default_value = (*pr.side_a, 1.0)
        _sock(node.inputs, "B_Color").default_value = (*pr.side_b, 1.0)
        mat.diffuse_color = (*pr.side_a, 1.0)   # colore mostrato in Solid con Color = Material


def set_material(mesh, pr):
    mat = _material_sides() if pr.color_mode == "TWOSIDE" else _material()
    if len(mesh.materials):
        mesh.materials[0] = mat
    else:
        mesh.materials.append(mat)
    if pr.color_mode == "TWOSIDE":
        _sync_sides(pr)


def sides_update(self, context):
    _sync_sides(self)


def _set_colors(mesh, rgba):
    for ca in list(mesh.color_attributes):
        if ca.name == "Col":
            mesh.color_attributes.remove(ca)
    if rgba is None:
        return
    ca = mesh.color_attributes.new("Col", "FLOAT_COLOR", "POINT")
    ca.data.foreach_set("color", rgba.astype(np.float32).ravel())
    mesh.color_attributes.active_color = ca


def action_fcurves(idblock):
    """F-curve dell'animazione di un ID: Blender 5.x (slot/channelbag) e <= 4.x."""
    ad = idblock.animation_data
    act = ad.action if ad else None
    if act is None:
        return []
    if hasattr(act, "fcurves"):
        return list(act.fcurves)
    out = []
    slot = getattr(ad, "action_slot", None)
    for layer in act.layers:
        for strip in layer.strips:
            cb = strip.channelbag(slot) if slot is not None else None
            if cb is not None:
                out.extend(cb.fcurves)
    return out


def fill_mesh(mesh, geo):
    mesh.clear_geometry()
    mesh.from_pydata(geo["verts"].tolist(), [], geo["faces"])
    try:
        mesh.polygons.foreach_set("use_smooth", [True] * len(mesh.polygons))
    except Exception:
        pass
    mesh.update()
    _set_colors(mesh, geo["rgba"])


_THK = "Weierstrass Thickness"


def sync_thickness(obj, pr):
    """Spessore come modificatore Solidify (non distruttivo, centrato sulla superficie)."""
    mod = obj.modifiers.get(_THK)
    if pr.thickness <= 0.0:
        if mod is not None:
            obj.modifiers.remove(mod)
        return
    if mod is None:
        mod = obj.modifiers.new(_THK, 'SOLIDIFY')
        mod.offset = 0.0
        mod.use_even_offset = True
    mod.thickness = pr.thickness * pr.target_size


def thickness_update(self, context):
    obj = bpy.data.objects.get(self.obj_name)
    if obj is not None and obj.type == 'MESH' and "wei_sig" in obj:
        sync_thickness(obj, self)


def _apply(obj, pr):
    p = read_params(pr)
    sig = signature(p)
    mesh = obj.data
    if mesh.shape_keys is not None:
        return
    geo = build(p, pr.angle)
    pr.status = geo.get("warn") or ""
    if obj.get("wei_sig") == sig and obj.get("wei_topo") == geo["topo"] \
            and len(mesh.vertices) == len(geo["verts"]):
        mesh.vertices.foreach_set("co", geo["verts"].ravel())
        mesh.update()
    else:
        fill_mesh(mesh, geo)
        obj["wei_sig"] = sig
        obj["wei_topo"] = geo["topo"]
        set_material(mesh, pr)
    sync_thickness(obj, pr)


def live_update(self, context):
    if not self.live:
        return
    obj = bpy.data.objects.get(self.obj_name)
    if obj is None or obj.type != 'MESH' or "wei_sig" not in obj:
        return
    try:
        _apply(obj, self)
    except Exception as e:  # non bloccare la UI
        self.status = str(e)[:160]
        print("Weierstrass:", e)
