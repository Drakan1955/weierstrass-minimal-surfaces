# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Costantino Vita ("Drakan")
"""The N-sidebar panel."""

import bpy


class WEI_PT_panel(bpy.types.Panel):
    bl_label = "Weierstrass"
    bl_idname = "WEI_PT_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Weierstrass"

    def draw(self, context):
        lay = self.layout
        pr = context.scene.wei_props
        lay.operator_menu_enum("wei.apply_preset", "preset", text="Preset gallery", icon="PRESET")
        lay.prop(pr, "surface", text="")
        box = lay.box()
        box.label(text="Domain")
        s = pr.surface
        if s in {"ENNEPER", "JORGE_MEEKS"}:
            box.prop(pr, "k")
            box.prop(pr, "radius")
        elif s == "FREE":
            box.prop(pr, "expr_f")
            box.prop(pr, "expr_g")
            box.prop(pr, "radius")
            box.operator_menu_enum("wei.free_preset", "preset", text="Examples")
            if pr.status:
                box.label(text=pr.status, icon='ERROR')
        elif s == "SCHERK":
            box.prop(pr, "radius")
            box.prop(pr, "tiles")
        elif s == "SADDLE":
            box.prop(pr, "k")
            box.prop(pr, "spread")
            box.prop(pr, "rho")
            box.prop(pr, "copies")
        elif s in ("COSTA", "CHEN_GACK"):
            box.prop(pr, "end_cut")
        elif s == "COSTA_HM":
            box.prop(pr, "genus")
            box.prop(pr, "end_cut")
        elif s == "RIEMANN":
            box.prop(pr, "tau")
            box.prop(pr, "periods")
            box.prop(pr, "end_cut")
        elif s == "BOUR":
            box.prop(pr, "k")
            box.prop(pr, "radius")
        elif s == "RICHMOND":
            box.prop(pr, "k")
            box.prop(pr, "radius")
            box.prop(pr, "end_cut")
        elif s == "SCHWARZ_H":
            box.prop(pr, "a_h")
            box.prop(pr, "hfrac")
        elif s == "CATENOID":
            box.prop(pr, "h")
            box.prop(pr, "turns")
        elif s == "HENNEBERG":
            box.prop(pr, "h")
        elif s == "CATALAN":
            box.prop(pr, "width_u")
            box.prop(pr, "half_v")
        box = lay.box()
        box.label(text="Associate family")
        box.prop(pr, "angle", slider=True)
        box.prop(pr, "live")
        box = lay.box()
        box.label(text="Mesh and color")
        box.prop(pr, "res_r")
        box.prop(pr, "res_phi")
        box.prop(pr, "target_size")
        box.prop(pr, "color_mode")
        if pr.color_mode in ("GAUSS", "HEIGHT"):
            row = box.row(align=True)
            row.prop(pr, "palette", text="")
            row.prop(pr, "palette_rev", text="", icon='ARROW_LEFTRIGHT', toggle=True)
        elif pr.color_mode == "TWOSIDE":
            cols = box.split(factor=0.5)
            for name, lab in (("side_a", "A:"), ("side_b", "B:")):
                cell = cols.split(factor=0.22, align=True)
                cell.label(text=lab)
                cell.prop(pr, name, text="")
            box.label(text="A: normal side; B: opposite side", icon='INFO')
            if pr.surface == "HENNEBERG":
                box.label(text="Henneberg is non-orientable: A and B", icon='ERROR')
                box.label(text="swap along the edge of the drawing.")
        box = lay.box()
        box.label(text="Clip and thickness")
        row = box.row(align=True)
        row.prop(pr, "clip", text="Sphere clip")
        sub = row.row(align=True)
        sub.active = pr.clip
        sub.prop(pr, "clip_radius", text="")
        box.prop(pr, "thickness")
        lay.operator("wei.generate", icon='MESH_UVSPHERE')
        box = lay.box()
        box.label(text="Morph animation")
        row = box.row(align=True)
        row.prop(pr, "morph_start")
        row.prop(pr, "morph_end")
        box.prop(pr, "morph_steps")
        box.prop(pr, "morph_frames")
        box.operator("wei.bake_morph", icon='SHAPEKEY_DATA')
        box = lay.box()
        box.label(text="Parameters (JSON file)")
        row = box.row(align=True)
        row.operator("wei.export_params", text="Export", icon='EXPORT')
        row.operator("wei.import_params", text="Import", icon='IMPORT')
