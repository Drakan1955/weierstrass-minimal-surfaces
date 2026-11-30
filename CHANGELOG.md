# Changelog

## 1.0.1
- Code reorganised after the review on extensions.blender.org: the add-on is now a package of modules (`math_core`, `tori`, `mesh`, `builder`, `expr`, `catalog`, `i18n`, `blender_utils`, `props`, `operators`, `panel`) instead of a single file.
- The free expressions f(z), g(z) are now evaluated by a whitelisted AST evaluator; the add-on no longer uses `eval` or `exec`.
- Removed the optional `bpy` import: plain `register()` / `unregister()`.
- The generated geometry is identical to 1.0.0 (checked vertex by vertex on all presets, with clip, thickness, associate angle and baked morph, in Blender 4.2 and 5.3).

## 1.0.0
- First public release. Same code as 0.12.1; the 0.x entries below are the development history.

## 0.12.1
- Fix: Sphere clip left a jagged rim. Polygons crossing the sphere are now cut exactly along their edges (the cut produces some triangles and pentagons), so the rim lies on the sphere.

## 0.12.0
- New: **Thickness**, a non-destructive Solidify shell (fraction of the object size) for printing and rendering.
- New: **Sphere clip**, cuts the parts of the surface outside a sphere (useful for surfaces that extend to infinity); the baked morph keeps a constant topology.
- Both options are saved in the parameters JSON file; Italian translation included.

## 0.11.2
- Fix: Chen-Gackstatter is now a properly closed torus with one boundary (Euler characteristic -1). Before, the opposite sides of the fundamental square were not welded, leaving a second boundary loop. The number of columns is rounded up to a multiple of 8 for this surface.

## 0.11.1
- Fix: Costa-Hoffman-Meeks of high genus (3 and up) had a twisted patch of mesh around the regular point of the central cell, visible in genus 8.

## 0.11.0
- New surface: Costa-Hoffman-Meeks, Costa's surface generalised to genus k (new **Genus** parameter, 1–8; genus 1 is the Costa surface). One planar end and two catenoidal ends; k+1 tunnels in the planar end.
- Three new presets (genus 2, 3, 5).

## 0.10.2
- Licence header (GPL-3.0-or-later) in the source, Blender Extensions manifest and repository files.
- Fix: "Export parameters" failed when the add-on was installed as an extension (Blender removes `bl_info` from the module); the version is now read from an internal copy.

## 0.10.1
- Tooltips: every property, enum item and operator now has a description (the Generate button had none).

## 0.10.0
- Interface in English, with an Italian translation (`it_IT`) registered through `bpy.app.translations`. Further languages can be added as extra dictionaries.

## 0.9.x
- 0.9.0: colour mode "Two sides (A/B)" with its own material.
- 0.9.2: self-repairing materials (a broken or old `WEI_Surface` / `WEI_TwoSides` material is rebuilt).

## 0.8.0
- Selectable colour palettes with an Invert option; export / import of the parameters as JSON.

## 0.7.x
- Preset gallery (32 ready-made configurations), menu reordered by family, pole warning for the free surface.

## 0.1 – 0.6
- First surfaces (Enneper, catenoid–helicoid, Henneberg, Scherk, Catalan, Jorge-Meeks, Saddle Tower, Schwarz H, Costa, Chen-Gackstatter, Riemann, Bour, Richmond), associate family with animation, free f(z), g(z) input.

The full version history is at the top of `weierstrass_minimal_surfaces/__init__.py`.
