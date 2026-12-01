<p align="center"><img src="docs/images/icon.png" width="128" alt="Weierstrass Minimal Surfaces"></p>

# Weierstrass Minimal Surfaces

A Blender add-on that builds **minimal surfaces** from the **Weierstrass representation**, with the **associate family** (the continuous deformation of a surface into its conjugate) controlled by a single slider and animatable. It is part of a series of add-ons on mathematical surfaces; the first one is [Hyperslice](https://github.com/Drakan1955/hyperslice).

**Install from Blender Extensions:** [extensions.blender.org/add-ons/weierstrass-minimal-surfaces](https://extensions.blender.org/add-ons/weierstrass-minimal-surfaces/)

![Gallery](docs/images/gallery.png)

Bottom row: Costa–Hoffman–Meeks surfaces (CHM) of genus 2, 3, 5 and 8.

## Surfaces

| Family | Surfaces |
|---|---|
| Simply connected | Enneper (k lobes), Bour (order k), Richmond, Henneberg (non-orientable), Catenoid ↔ Helicoid, Catalan, Jorge-Meeks (k-noid) |
| Periodic | Scherk (doubly and singly periodic, with tiling), Saddle Tower (Karcher), Schwarz H (fundamental patch), Riemann |
| Genus greater than 0 | Costa, Costa-Hoffman-Meeks (genus k = 1…8), Chen-Gackstatter |
| Free | Type your own **f(z)** and **g(z)**; the surface is X = Re ∫ ( f(1−g²)/2, i f(1+g²)/2, f g ) dz |

A **preset gallery** with 35 ready-made configurations sets the parameters and generates the object in one click.

## Features

- **Associate family**: one angle θ turns the surface into its conjugate (catenoid → helicoid, Scherk doubly periodic → singly periodic…). "Create morph animation" bakes it into shape keys on the timeline.
- **Colour**: by Gaussian curvature (log scale, invariant along the family), by height, or a different colour on each side of the surface ("Two sides"). Eight palettes, with an Invert option.
- **Clip and thickness**: *Sphere clip* cuts the parts of the surface outside a sphere; *Thickness* turns the surface into a shell (a Solidify modifier you can still edit or apply).
- **Parameters** saved and loaded as JSON files, with a schema shared by the whole series.
- **Live update** while a parameter changes, with the mesh resolution under your control.
- Interface in **English**, with an **Italian** translation that follows the Blender language. Other languages can be added as extra dictionaries.

## Requirements

Blender **4.2** or later. Tested on 4.2 LTS and 5.3. Needs NumPy, which ships with Blender.

## Installation

**Recommended:** in Blender open **Edit › Preferences › Get Extensions**, search for *Weierstrass Minimal Surfaces* and press **Install**. Updates arrive automatically.

**Manual install:**

1. Download `weierstrass_minimal_surfaces-X.Y.Z-extension.zip` from the [Releases](../../releases) page.
2. In Blender: **Edit › Preferences › Get Extensions**, open the drop-down at the top right, choose **Install from Disk…** and pick the zip.

## Quick start

1. In the 3D Viewport press **N** and open the **Weierstrass** tab.
2. Open **Preset gallery** and pick, for example, *Costa*.
3. Change the **Domain** parameters, or the **Associate family** angle: with *Update in real time* on, the mesh follows.
4. Pick a **Palette** or the **Two sides (A/B)** colour mode. To see the colours in Solid mode, set *Viewport Shading › Color* to *Attribute*; in Material Preview and Rendered they show up by themselves.
5. For an animation, set the start and end angles and press **Create morph animation**.

## Known limits

- Chen-Gackstatter is the genus-1 surface; the higher-genus members of the family are not included yet.
- For θ ≠ 0 the associate family of Costa, Costa-Hoffman-Meeks and Chen-Gackstatter is not periodic: seams appear near the ends.
- Tiling and reflected copies work only at θ = 0 and are not part of the morph animation.
- Schwarz H is only the fundamental patch; for Riemann the size refers to the fundamental piece.
- Henneberg is non-orientable: with the "Two sides" colours, A and B swap along the boundary of the drawing.
- The free surface evaluates `f` and `g` with a restricted parser (no arbitrary code). Poles inside the disk are reported with a warning.

## Italiano

Add-on di Blender che costruisce **superfici minime** dalla **rappresentazione di Weierstrass**, con la **famiglia associata** controllata da un solo cursore e animabile. L'interfaccia è in inglese e si traduce in italiano quando Blender è impostato in italiano (*Edit › Preferences › Interface › Language*; per i suggerimenti attivare anche *Tooltips*).

Installazione: cercare *Weierstrass Minimal Surfaces* in *Edit › Preferences › Get Extensions* e premere *Install*, oppure [Blender Extensions](https://extensions.blender.org/add-ons/weierstrass-minimal-surfaces/). In alternativa, scaricare lo zip `…-extension.zip` dalla pagina [Releases](../../releases), poi *Edit › Preferences › Get Extensions › Install from Disk…*.

## Licence

GPL-3.0-or-later. See [LICENSE](LICENSE).

## Credits and contact

Author: Costantino Vita ("Drakan"), with Claude (Anthropic). The choice of surfaces was inspired by the program 3D-XplorMath.
Contact: drakan.addons@gmail.com — or open an [issue](../../issues).
