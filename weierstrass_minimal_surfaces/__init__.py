# Weierstrass Minimal Surfaces - Drakan
# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Costantino Vita ("Drakan")
#
# VERSION HISTORY
# v0.1.0  (21/11/2026) First version: Enneper (k lobes), Catenoid-Helicoid, Henneberg, Scherk,
#                      Catalan, Jorge-Meeks (k-noid); associate family with a theta slider;
#                      color by Gaussian curvature or height; morph animation with shape keys.
#                      Tested in Blender 5.3.
# v0.2.0  (21/11/2026) Added Saddle Tower (Karcher, 2k wings, end spread, reflected copies) and
#                      Schwarz H (fundamental piece, parameter a).
# v0.2.1  (21/11/2026) Fix: the Saddle Tower is now normalized on its full extent (wings
#                      included) like the other surfaces; before it came out 2-5 times larger.
# v0.3.0  (21/11/2026) Added Costa and Chen-Gackstatter (elliptic functions of the square lattice
#                      Z+iZ via theta series); "End cut" parameter. Note: for theta different
#                      from 0 the associate family is not doubly periodic (jumps/seams near the ends).
# v0.3.1  (21/11/2026) Fix: the Costa mesh had two irregular areas on the hole boundary; it now
#                      uses a structured polar grid, with radii refined near the catenoidal ends
#                      and exact square edges.
# v0.3.2  (21/11/2026) Fix: the mouth of the catenoidal ends of Costa had few vertices (polygonal
#                      look): radii refined with adaptive density. Animating without a surface
#                      now shows an add-on warning instead of an error.
# v0.3.3  (21/11/2026) Fix: Costa mesh rebuilt. The torus is split into 4 square cells, each with a
#                      polar grid centered on the end (or on the regular point): regular quads,
#                      uniform circular mouths, welded boundary vertices (at theta=0 the surface
#                      is closed, only the hole boundaries stay open).
# v0.3.4  (21/11/2026) Fix: Costa rings with uniform 3D arc length; before, the quads along the
#                      hole boundary were extremely thin slivers (dotted rim).
# v0.4.0  (21/11/2026) New surfaces: Riemann (rectangular torus, parameter tau, periods repeated
#                      along the translation), Bour (order k) and Richmond. Generalized
#                      rectangular-cell builder (used by Costa and Riemann). For Riemann the scale
#                      refers to the fundamental piece: repeated periods extend it beyond the size given.
# v0.5.0  (21/11/2026) Scherk tiling: "Repeats" parameter (0-3): copies of the piece on a checkerboard,
#                      touching along the vertical lines (only at theta = 0).
#                      Catalan extends in length with "Width u" (already present).
# v0.6.0  (21/11/2026) New entry "Free Weierstrass": type f(z) and g(z) (complex variable z;
#                      + - * / ^, pi, e, i, sin, cos, exp, log, sqrt ...), adjustable disk radius,
#                      numerical integration. Restricted evaluation (no arbitrary code), ready-made
#                      examples, error messages in the panel.
# v0.7.0  (21/11/2026) Preset gallery: "Preset gallery" menu in the panel with 32 ready-made
#                      configurations (Enneper, catenoid/helicoid, Scherk, Catalan, Jorge-Meeks, Saddle
#                      Tower, Schwarz H, Bour, Richmond, Riemann, Costa, Chen-Gackstatter, free).
#                      Each entry resets the parameters to their defaults, sets them and generates a
#                      new object named after the preset; resolution, size and color stay as chosen.
# v0.7.1  (21/11/2026) Surface menu and gallery reordered by family: simply connected, periodic,
#                      genus greater than 0, free (last).
# v0.7.2  (22/11/2026) Free Weierstrass: panel warning if f or g have a pole (or non-finite values)
#                      inside the disk, even far from the origin; the mesh is still generated.
#                      No warning on presets.
# v0.8.0  (22/11/2026) Selectable color palettes (Rainbow default, Logo teal and orange, Viridis,
#                      Magma, Blue-red, Ocean, Earth, Grays) with an "Invert" option; export and
#                      import of the parameters to a JSON file (schema shared by the plug-in series).
#                      The pole check of the free surface is from 0.7.2.
# v0.9.0  (22/11/2026) Color mode "Two sides (A/B)": one color for each side of the surface (defaults
#                      orange and teal, editable) with a dedicated material "WEI_TwoSides". For
#                      Henneberg, non-orientable, the panel warns that the two sides swap along the edge.
# v0.9.1  (22/11/2026) "Two sides" panel: the letters A and B sit next to their colors, with colons,
#                      in two columns of equal width.
# v0.9.2  (22/11/2026) Fix: if the file already held a broken WEI_Surface or WEI_TwoSides material
#                      (or one from an earlier version, colors not connected), it was reused and the
#                      surface stayed gray in Material Preview and Rendered. The material is now
#                      checked and rebuilt when needed.
# v0.10.0 (22/11/2026) Translation: the base language of the interface is now English; Italian
#                      (it_IT) is a translation dictionary registered with bpy.app.translations,
#                      so Blender in Italian shows the Italian interface and every other language
#                      shows English. Messages built at run time are translated as well. More
#                      languages can be added as further dictionaries. Object names stay in English.
# v0.10.1 (22/11/2026) Fix: tooltips were missing on the Generate button ("undocumented operator")
#                      and on many properties and enum items (Height, None, Surface, Domain radius,
#                      resolutions, sides A/B, morph settings ...). Every property now has a
#                      description, in English and Italian; preset menu entries show the description
#                      of their surface family.
# v0.10.2 (22/11/2026) Licence header (GPL-3.0-or-later) added, for the Blender Extensions package.
#                      Fix: when installed as an extension Blender removes bl_info from the module,
#                      so "Export parameters" failed; the version is now read from _VERSION.
# v0.11.0 (22/11/2026) Added the Costa-Hoffman-Meeks surfaces: Costa's surface generalised to genus k
#                      (Genus 1 = Costa), with one planar end and two catenoidal ends. Built from
#                      4 polar cells over 2(k+1) glued square tiles; Euler characteristic checked.
#                      New parameter Genus (1-8) and presets for genus 2, 3 and 5.
# v0.11.1 (22/11/2026) Fix: Costa-Hoffman-Meeks of high genus (from 3 up) had a twisted patch of mesh
#                      around the regular point of the central cell (visible in genus 8); the
#                      series expansion there used z instead of its conjugate on the mirrored tiles.
# v0.11.2 (23/11/2026) Fix: Chen-Gackstatter was not a closed torus: the opposite sides of the
#                      fundamental square were left unwelded (two boundary loops, Euler characteristic
#                      0 instead of -1). They are now welded at theta = 0 and the square corners are
#                      mesh vertices (the number of columns is rounded up to a multiple of 8);
#                      the baked morph keeps a constant topology.
# v0.12.0 (23/11/2026) New: Thickness (non-destructive Solidify shell) and Sphere clip (cuts the parts
#                      outside a sphere; the baked morph keeps a constant topology). Both are saved
#                      in the parameters JSON file.
# v0.12.1 (23/11/2026) Fix: the Sphere clip left a jagged rim (whole faces were kept or dropped);
#                      the polygons crossing the sphere are now cut exactly on their edges, so the
#                      rim lies on the sphere. The baked morph keeps a constant topology.
# v1.0.0 (23/11/2026) First public release. Same code as 0.12.1; the 0.x numbering was the
#                      development history (kept above).
# v1.0.1 (30/11/2026) Code reorganised after the review on extensions.blender.org: the single file is now
#                      a package of modules (math, mesh, colours, properties, operators, panel, translations);
#                      the free expressions f(z), g(z) are evaluated by a whitelisted AST evaluator (no
#                      eval or exec); no more optional bpy import, plain register()/unregister(). The
#                      geometry is identical to 1.0.0.
#
bl_info = {
    "name": "Weierstrass Minimal Surfaces",
    "author": "Drakan",
    "version": (1, 0, 1),
    "blender": (4, 2, 0),
    "location": "View3D > Sidebar (N) > Weierstrass",
    "description": "Minimal surfaces from the Weierstrass representation, with an animatable associate family",
    "category": "Add Mesh",
}
_VERSION = bl_info["version"]   # copy: as an extension Blender removes bl_info from the module

import bpy
from bpy.props import PointerProperty

from .i18n import translations_dict
from .operators import (WEI_OT_apply_preset, WEI_OT_bake_morph, WEI_OT_export_params, WEI_OT_free_preset,
                        WEI_OT_generate, WEI_OT_import_params)
from .panel import WEI_PT_panel
from .props import WEI_Props

_classes = (WEI_Props, WEI_OT_generate, WEI_OT_bake_morph, WEI_OT_apply_preset, WEI_OT_free_preset,
            WEI_OT_export_params, WEI_OT_import_params, WEI_PT_panel)


def register():
    try:
        bpy.app.translations.unregister(__name__)
    except (ValueError, KeyError):
        pass
    bpy.app.translations.register(__name__, translations_dict())
    for c in _classes:
        bpy.utils.register_class(c)
    bpy.types.Scene.wei_props = PointerProperty(type=WEI_Props)


def unregister():
    del bpy.types.Scene.wei_props
    for c in reversed(_classes):
        bpy.utils.unregister_class(c)
    try:
        bpy.app.translations.unregister(__name__)
    except (ValueError, KeyError):
        pass
