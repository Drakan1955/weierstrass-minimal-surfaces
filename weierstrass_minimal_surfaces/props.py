# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Costantino Vita ("Drakan")
"""Property group with all the settings of the panel."""

import bpy
from bpy.props import (BoolProperty, EnumProperty, FloatProperty, FloatVectorProperty, IntProperty, StringProperty)
from .blender_utils import live_update, sides_update, thickness_update
from .catalog import SURFACES
from .mesh import PALETTES, hex_lin


class WEI_Props(bpy.types.PropertyGroup):
    surface: EnumProperty(name="Surface", description="Minimal surface to generate", items=SURFACES, default="ENNEPER", update=live_update)
    angle: FloatProperty(name="Angle θ (°)", description="Associate family angle: 0 = base surface, 90 = conjugate",
                         default=0.0, min=-360.0, max=720.0, update=live_update)
    k: IntProperty(name="k", description="Number of lobes / ends", default=1, min=1, max=10, update=live_update)
    genus: IntProperty(name="Genus", description="Genus k of the Costa-Hoffman-Meeks surface (number of handles); 1 is the Costa surface", default=2, min=1, max=8, update=live_update)
    radius: FloatProperty(name="Domain radius", description="Radius of the domain disk in the parameter plane (larger = a bigger portion of the surface)", default=1.2, min=0.1, max=3.0, update=live_update)
    h: FloatProperty(name="Half-height (ln r)", description="Half-range of the parameter ln r: how far the surface extends (catenoid, Henneberg)", default=1.2, min=0.2, max=3.0, update=live_update)
    turns: FloatProperty(name="Turns", description="Turns of the helicoid", default=1.0, min=0.25, max=6.0, update=live_update)
    width_u: FloatProperty(name="Width u (×π)", description="Width of the Catalan strip along u, in multiples of π", default=2.0, min=0.5, max=8.0, update=live_update)
    half_v: FloatProperty(name="Half-height v", description="Half-height of the Catalan strip along v", default=2.0, min=0.5, max=4.0, update=live_update)
    res_r: IntProperty(name="Radial resolution", description="Number of mesh rows (radial, or along the first parameter)", default=96, min=8, max=600, update=live_update)
    res_phi: IntProperty(name="Angular resolution", description="Number of mesh columns around the surface", default=128, min=8, max=800, update=live_update)
    target_size: FloatProperty(name="Size", description="Overall size of the generated surface, in Blender units", default=2.0, min=0.1, max=100.0, update=live_update)
    color_mode: EnumProperty(name="Color", description="How the surface is colored", default="GAUSS", update=live_update, items=[
        ("GAUSS", "Gaussian curvature", "Color from |K| (log scale, invariant along the family)"),
        ("HEIGHT", "Height (Z)", "Color from the Z coordinate"),
        ("TWOSIDE", "Two sides (A/B)", "One color for each side of the surface: A on the normal side, B on the opposite side"),
        ("NONE", "None", "No color mapping")])
    side_a: FloatVectorProperty(name="Side A", description="Color of side A, the side the normal points to", subtype='COLOR', size=3, min=0.0, max=1.0,
                                default=tuple(float(x) for x in hex_lin(["#F2A65A"])[0]), update=sides_update)
    side_b: FloatVectorProperty(name="Side B", description="Color of side B, the opposite side", subtype='COLOR', size=3, min=0.0, max=1.0,
                                default=tuple(float(x) for x in hex_lin(["#4FB7B3"])[0]), update=sides_update)
    palette: EnumProperty(name="Palette", description="Color scale used for curvature or height",
                          default="RAINBOW", update=live_update,
                          items=[(p[0], p[1], p[2]) for p in PALETTES])
    palette_rev: BoolProperty(name="Invert", description="Reverses the color scale", default=False, update=live_update)
    live: BoolProperty(name="Update in real time", description="Regenerate the surface as soon as a parameter changes", default=True)
    obj_name: StringProperty(default="")
    spread: FloatProperty(name="End spread", description="1 = equally spaced ends (regular Karcher tower); smaller values bring the ends together in pairs",
                          default=1.0, min=0.05, max=1.0, update=live_update)
    rho: FloatProperty(name="Disk radius", description="Closer to 1 = longer wings and a more accurate edge",
                       default=0.999, min=0.5, max=0.9995, update=live_update)
    copies: IntProperty(name="Reflected copies", description="Bands added above and below (only at θ = 0°)",
                        default=0, min=0, max=4, update=live_update)
    a_h: FloatProperty(name="Parameter a", description="Schwarz H family (0 < a < 1; as a→1 it tends to the tower with k=3)",
                       default=0.5, min=0.05, max=0.95, update=live_update)
    hfrac: FloatProperty(name="Patch extent", description="Fraction of the fundamental domain covered by the patch (closer to 1 = larger piece)", default=0.98, min=0.2, max=0.999, update=live_update)
    tau: FloatProperty(name="τ (lattice)", description="Period ratio of the Riemann torus: changes the spacing and shape of the necks",
                       default=1.0, min=0.4, max=2.5, update=live_update)
    expr_f: StringProperty(name="f(z)", description="Holomorphic function f (variable z; allowed: + - * / ^ ( ), pi, e, i, sin, cos, exp, log, sqrt ...)",
                           default="1", update=live_update)
    expr_g: StringProperty(name="g(z)", description="Gauss map g (holomorphic or meromorphic)",
                           default="z", update=live_update)
    status: StringProperty(name="Status", description="Messages and warnings from the last generation", default="")
    tiles: IntProperty(name="Repeats (tiling)", description="Copies of the Scherk piece around the central one (only at θ = 0°)",
                       default=0, min=0, max=3, update=live_update)
    periods: IntProperty(name="Repeated periods", description="Periods added on each side along the translation (Riemann)",
                         default=1, min=0, max=4, update=live_update)
    end_cut: FloatProperty(name="End cut", description="Radius of the hole around the ends (Costa, Costa-Hoffman-Meeks, Chen-Gackstatter)",
                           default=0.3, min=0.03, max=0.37, update=live_update)
    clip: BoolProperty(name="Clip with a sphere", description="Cut the parts of the surface outside a sphere (useful for surfaces that extend to infinity)",
                       default=False, update=live_update)
    clip_radius: FloatProperty(name="Clip radius", description="Radius of the clipping sphere, as a fraction of the half-size of the surface",
                               default=0.8, min=0.1, max=1.5, update=live_update)
    thickness: FloatProperty(name="Thickness", description="Turns the surface into a shell with this thickness (a Solidify modifier, as a fraction of the object size); 0 = off",
                             default=0.0, min=0.0, max=0.5, update=thickness_update)
    morph_start: FloatProperty(name="From (°)", description="Starting angle θ of the morph", default=0.0, min=-360.0, max=720.0)
    morph_end: FloatProperty(name="To (°)", description="Final angle θ of the morph", default=90.0, min=-360.0, max=720.0)
    morph_steps: IntProperty(name="Steps", description="Number of shape keys (angles sampled between start and end)", default=24, min=2, max=120)
    morph_frames: IntProperty(name="Frames", description="Length of the animation on the timeline, in frames", default=120, min=2, max=10000)
