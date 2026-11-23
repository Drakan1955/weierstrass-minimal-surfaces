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
#
bl_info = {
    "name": "Weierstrass Minimal Surfaces",
    "author": "Drakan",
    "version": (1, 0, 0),
    "blender": (4, 2, 0),
    "location": "View3D > Sidebar (N) > Weierstrass",
    "description": "Minimal surfaces from the Weierstrass representation, with an animatable associate family",
    "category": "Add Mesh",
}
_VERSION = bl_info["version"]   # copia: come estensione Blender elimina bl_info dal modulo

import ast
import json
import math
import os
import numpy as np

try:
    import bpy
    from bpy.props import (BoolProperty, EnumProperty, FloatProperty, FloatVectorProperty,
                           IntProperty, PointerProperty, StringProperty)
    from bpy_extras.io_utils import ExportHelper, ImportHelper
    _HAS_BPY = True
except ImportError:  # modulo importato fuori da Blender (test)
    _HAS_BPY = False

TWO_PI = 2.0 * math.pi


def _tr(msg):
    """Traduce msg (msgid inglese) nella lingua dell'interfaccia; fuori da Blender restituisce msg."""
    if _HAS_BPY:
        return bpy.app.translations.pgettext_iface(msg)
    return msg


def _tr_rpt(msg):
    """Come _tr, per i messaggi di report (barra di stato / Info)."""
    if _HAS_BPY:
        f = getattr(bpy.app.translations, "pgettext_rpt", bpy.app.translations.pgettext_iface)
        return f(msg)
    return msg

# ----------------------------------------------------------------------------
#  MATEMATICA
#  Ogni superficie e' una mappa olomorfa Phi(w) = (Phi1, Phi2, Phi3) con
#  somma dei quadrati delle derivate = 0 (conformita').
#  La superficie e' X = Re( e^{i theta} * Phi ); theta e' l'angolo della
#  famiglia associata (0 = superficie base, 90 = coniugata).
# ----------------------------------------------------------------------------

SURFACES = [
    ("ENNEPER", "Enneper (k lobes)", "Enneper surface with k-fold lobe symmetry"),
    ("BOUR", "Bour", "Bour surface of order k (f = z^(k-1), g = z); k = 1 gives Enneper"),
    ("RICHMOND", "Richmond", "Richmond surface (f = 1/z^2, g = z^k): one planar end"),
    ("HENNEBERG", "Henneberg", "Henneberg surface, non-orientable"),
    ("CATENOID", "Catenoid - Helicoid", "Catenoid (0°) deforming into the helicoid (90°)"),
    ("CATALAN", "Catalan", "Catalan surface, contains cycloids"),
    ("JORGE_MEEKS", "Jorge-Meeks (k-noid)", "Surface with k catenoidal ends"),
    ("SCHERK", "Scherk", "Doubly periodic Scherk surface (0°) and singly periodic one (90°)"),
    ("SADDLE", "Saddle Tower (Karcher)", "Karcher tower with 2k ends (0°) and its conjugate, a Jenkins-Serrin graph (90°)"),
    ("SCHWARZ_H", "Schwarz H (patch)", "Fundamental piece of Schwarz's H family"),
    ("RIEMANN", "Riemann", "Riemann's periodic surface: stacked planes joined by necks, parameter tau"),
    ("COSTA", "Costa", "Costa surface: a torus with one planar end and two catenoidal ends"),
    ("COSTA_HM", "Costa-Hoffman-Meeks (genus k)", "Costa surface generalised to genus k: one planar end and two catenoidal ends, k handles"),
    ("CHEN_GACK", "Chen-Gackstatter", "Enneper with one handle: a torus with a single Enneper-type end"),
    ("FREE", "Free Weierstrass", "Enter f(z) and g(z): surface X = Re( int f (1-g^2)/2, i f (1+g^2)/2, f g dz )"),
]


_SURF_DESC = {i: d for i, l, d in SURFACES}

# Galleria di preset: (id, etichetta, superficie, parametri); None = separatore nel menu.
# I parametri non indicati tornano al valore predefinito; risoluzione, dimensione e colore
# restano quelli scelti dall'utente.
PRESETS = [
    ("ENN1", "Enneper - classic", "ENNEPER", dict(k=1, radius=1.2)),
    ("ENN2", "Enneper - 2 lobes", "ENNEPER", dict(k=2, radius=1.0)),
    ("ENN3", "Enneper - 3 lobes", "ENNEPER", dict(k=3, radius=0.9)),
    None,
    ("BOUR2", "Bour - order 2", "BOUR", dict(k=2, radius=1.2)),
    ("BOUR3", "Bour - order 3", "BOUR", dict(k=3, radius=1.1)),
    ("RICH2", "Richmond", "RICHMOND", dict(k=2, radius=1.0)),
    ("RICH3", "Richmond - order 3", "RICHMOND", dict(k=3, radius=1.0)),
    None,
    ("HEN", "Henneberg", "HENNEBERG", dict()),
    ("CAT", "Catenoid", "CATENOID", dict()),
    ("CAT45", "Catenoid -> helicoid (45°)", "CATENOID", dict(angle=45.0)),
    ("HEL", "Helicoid (2 turns)", "CATENOID", dict(angle=90.0, turns=2.0)),
    None,
    ("CATA", "Catalan", "CATALAN", dict()),
    ("CATAL", "Catalan - long", "CATALAN", dict(width_u=4.0)),
    None,
    ("JM3", "Jorge-Meeks - 3-noid", "JORGE_MEEKS", dict(k=3, radius=0.95)),
    ("JM4", "Jorge-Meeks - 4-noid", "JORGE_MEEKS", dict(k=4, radius=0.95)),
    None,
    ("SCH", "Scherk - patch", "SCHERK", dict(radius=0.99)),
    ("SCH3", "Scherk - 3x3 checkerboard", "SCHERK", dict(radius=0.97, tiles=1)),
    ("SCHT", "Scherk - tower (90°)", "SCHERK", dict(angle=90.0, radius=0.99)),
    None,
    ("SAD2", "Saddle Tower - 4 wings", "SADDLE", dict(k=2)),
    ("SAD3", "Saddle Tower - 6 wings, 2 copies", "SADDLE", dict(k=3, copies=2)),
    ("SADG", "Saddle Tower - graph (90°)", "SADDLE", dict(k=2, angle=90.0)),
    ("SCHH", "Schwarz H - a = 0.5", "SCHWARZ_H", dict()),
    ("SCHH8", "Schwarz H - a = 0.8", "SCHWARZ_H", dict(a_h=0.8)),
    None,
    ("RIE1", "Riemann - tau 1 (self-conjugate)", "RIEMANN", dict(tau=1.0, periods=1)),
    ("RIE06", "Riemann - tau 0.6", "RIEMANN", dict(tau=0.6, periods=2)),
    ("RIE16", "Riemann - tau 1.6", "RIEMANN", dict(tau=1.6, periods=2)),
    None,
    ("COSTA", "Costa", "COSTA", dict(end_cut=0.3)),
    ("COSTA2", "Costa - small holes", "COSTA", dict(end_cut=0.15)),
    ("CHM2", "Costa-Hoffman-Meeks - genus 2", "COSTA_HM", dict(genus=2, end_cut=0.3)),
    ("CHM3", "Costa-Hoffman-Meeks - genus 3", "COSTA_HM", dict(genus=3, end_cut=0.3)),
    ("CHM5", "Costa-Hoffman-Meeks - genus 5", "COSTA_HM", dict(genus=5, end_cut=0.3)),
    ("CG", "Chen-Gackstatter", "CHEN_GACK", dict(end_cut=0.3)),
    None,
    ("FR1", "Free - g = sin(z)", "FREE", dict(expr_f="1", expr_g="sin(z)", radius=1.5)),
    ("FR2", "Free - g = exp(z)", "FREE", dict(expr_f="1", expr_g="exp(z)", radius=1.2)),
    ("FR3", "Free - f = z, g = z^2", "FREE", dict(expr_f="z", expr_g="z^2", radius=1.1)),
]
_PRESET_RESET = ("angle", "k", "genus", "radius", "h", "turns", "width_u", "half_v", "spread", "rho", "copies",
                 "a_h", "hfrac", "tau", "periods", "tiles", "end_cut", "expr_f", "expr_g")


def _phi_enneper(w, k):
    n = 2 * k + 1
    p1 = 0.5 * (w - w ** n / n)
    p2 = 0.5j * (w + w ** n / n)
    p3 = w ** (k + 1) / (k + 1)
    return p1, p2, p3


def _phi_catenoid(lw):
    z = np.exp(lw)
    return 0.5 * (-1.0 / z - z), 0.5j * (-1.0 / z + z), lw


def _phi_henneberg(z):
    p1 = 0.5 * (z - z ** 3 / 3.0 + z ** -3 / 3.0 - 1.0 / z)
    p2 = 0.5j * (z + z ** 3 / 3.0 + z ** -3 / 3.0 + 1.0 / z)
    p3 = 0.5 * (z ** 2 + z ** -2)
    return p1, p2, p3


def _phi_scherk(z):
    return (2.0 * np.arctan(z),
            1j * np.log((1.0 + z) / (1.0 - z)),
            np.log((1.0 + z * z) / (1.0 - z * z)))


def _phi_catalan(w):
    return w - np.sin(w), 1.0 - np.cos(w), 4j * np.cos(w / 2.0)


def _dphi_jorge_meeks(zeta, k):
    g = zeta ** (k - 1)
    f = 1.0 / (zeta ** k - 1.0) ** 2
    return 0.5 * f * (1.0 - g * g), 0.5j * f * (1.0 + g * g), f * g


_GL_X, _GL_W = np.polynomial.legendre.leggauss(24)

# --- espressioni libere f(z), g(z) (valutazione ristretta, niente codice arbitrario) ---------
_EXPR_FUNCS = {
    "sin": np.sin, "cos": np.cos, "tan": np.tan, "sinh": np.sinh, "cosh": np.cosh, "tanh": np.tanh,
    "exp": np.exp, "log": np.log, "ln": np.log, "sqrt": np.sqrt,
    "asin": np.arcsin, "acos": np.arccos, "atan": np.arctan, "arcsin": np.arcsin,
    "arccos": np.arccos, "arctan": np.arctan, "asinh": np.arcsinh, "acosh": np.arccosh,
    "atanh": np.arctanh, "arcsinh": np.arcsinh, "arccosh": np.arccosh, "arctanh": np.arctanh,
}
_EXPR_CONSTS = {"pi": math.pi, "e": math.e, "i": 1j, "j": 1j}
_EXPR_OK = (ast.Expression, ast.BinOp, ast.UnaryOp, ast.Call, ast.Name, ast.Constant, ast.Load,
            ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Pow, ast.USub, ast.UAdd)
_EXPR_CACHE = {}


def _free_warning(fz, gz, radius):
    """Avviso (stringa) se nel disco |z| < radius ci sono poli o valori non finiti fuori dai raggi
    di integrazione; None se tutto sembra regolare. Campiona il disco su una griglia polare."""
    r = radius * (np.arange(1, 81) / 80.0)
    a = (np.arange(240) + 0.37) * TWO_PI / 240.0
    z = r[:, None] * np.exp(1j * a)[None, :]
    try:
        with np.errstate(all="ignore"):
            f, g = fz(z), gz(z)
            h = np.abs(f) * (1.0 + np.abs(g) ** 2)
    except (ValueError, ArithmeticError, TypeError):
        return _tr("warning: f or g cannot be evaluated over the whole disk")
    if not np.isfinite(h).all():
        return _tr("warning: f or g not finite at some points of the disk (pole or branch): reducing the radius makes the surface more reliable")
    # un polo si riconosce perche' il massimo di h cresce di molto infittendo la griglia attorno
    # al punto di massimo, mentre per una funzione regolare resta praticamente uguale
    k = np.unravel_index(int(np.argmax(h)), h.shape)
    z0 = z[k]
    hmax = float(h[k])
    step = max(radius / 80.0, 1e-3)
    for _ in range(2):
        gx = (np.arange(-20, 21) / 20.0) * 1.5 * step
        zz = z0 + gx[:, None] + 1j * gx[None, :]
        with np.errstate(all="ignore"):
            hh = np.abs(fz(zz)) * (1.0 + np.abs(gz(zz)) ** 2)
        if not np.isfinite(hh).all():
            hh = np.where(np.isfinite(hh), hh, np.inf)
        j = np.unravel_index(int(np.argmax(hh)), hh.shape)
        if float(hh[j]) > 4.0 * hmax:
            return _tr("warning: possible pole of g or f in the disk: the mesh may be distorted, try reducing the radius")
        z0, hmax, step = zz[j], float(hh[j]), step / 10.0
    return None


def _compile_expr(text):
    """Compila un'espressione nella variabile z (complessa). Ammessi: + - * / ** ^, parentesi,
    pi, e, i, e le funzioni sin cos tan sinh cosh tanh exp log sqrt asin acos atan ..."""
    text = (text or "").strip().replace("^", "**")
    if not text:
        raise ValueError(_tr("empty expression"))
    fn = _EXPR_CACHE.get(text)
    if fn is not None:
        return fn
    try:
        tree = ast.parse(text, mode="eval")
    except SyntaxError:
        raise ValueError(_tr("invalid syntax: %s") % text)
    for node in ast.walk(tree):
        if not isinstance(node, _EXPR_OK):
            raise ValueError(_tr("element not allowed in: %s") % text)
        if isinstance(node, ast.Name) and node.id not in _EXPR_FUNCS and node.id not in _EXPR_CONSTS \
                and node.id != "z":
            raise ValueError(_tr("unknown name '%s' (use z, pi, e, i, sin, cos, ...)") % node.id)
        if isinstance(node, ast.Constant) and not isinstance(node.value, (int, float, complex)):
            raise ValueError(_tr("constant not allowed in: %s") % text)
        if isinstance(node, ast.Call) and (not isinstance(node.func, ast.Name)
                                           or node.func.id not in _EXPR_FUNCS or node.keywords):
            raise ValueError(_tr("call not allowed in: %s") % text)
    class _ToFloat(ast.NodeTransformer):   # niente interi enormi: 9**9**9 diventa overflow immediato
        def visit_Constant(self, node):
            if type(node.value) is int:
                return ast.copy_location(ast.Constant(float(node.value)), node)
            return node
    tree = ast.fix_missing_locations(_ToFloat().visit(tree))
    code = compile(tree, "<espressione>", "eval")
    env = dict(_EXPR_FUNCS)
    env.update(_EXPR_CONSTS)

    def fn(z, code=code, env=env):
        d = dict(env)
        d["z"] = z
        with np.errstate(all="ignore"):
            return eval(code, {"__builtins__": {}}, d) + 0.0 * z
    if len(_EXPR_CACHE) > 64:
        _EXPR_CACHE.clear()
    _EXPR_CACHE[text] = fn
    return fn


def _phi_radial(w, dphi):
    """Phi(w) = integrale numerico di dphi(zeta) d(zeta) lungo il raggio 0 -> w
    (pannelli geometrici verso t=1, per le singolarita' sul bordo)."""
    shape = w.shape
    wf = w.ravel()
    edges = [0.0] + [1.0 - 2.0 ** (-m) for m in range(1, 13)] + [1.0]
    tot = [np.zeros(wf.shape, complex) for _ in range(3)]
    for a, b in zip(edges[:-1], edges[1:]):
        t = 0.5 * (b - a) * _GL_X + 0.5 * (b + a)
        wt = 0.5 * (b - a) * _GL_W
        zeta = wf[:, None] * t[None, :]
        d = dphi(zeta)
        for c in range(3):
            tot[c] += (d[c] * wt[None, :]).sum(axis=1) * wf
    return tuple(c.reshape(shape) for c in tot)


def _phi_jorge_meeks(w, k):
    return _phi_radial(w, lambda z: _dphi_jorge_meeks(z, k))


def _dphi_saddle(zeta, n, c):
    """Torre di Karcher: g = z^(n-1), f = 1/(z^2n - 2 c z^n + 1), c = cos(n*theta_end)."""
    g = zeta ** (n - 1)
    f = 1.0 / (zeta ** (2 * n) - 2.0 * c * zeta ** n + 1.0)
    return 0.5 * f * (1.0 - g * g), 0.5j * f * (1.0 + g * g), f * g


def _dphi_schwarz_h(s, a):
    """Schwarz H nel piano s (z = s^2): g = z, eta = dz/w, w^2 = z (z^3+a^3)(z^3+a^-3)
    => eta = 2 ds / sqrt((s^6+a^3)(s^6+a^-3)); Phi' = ((1-g^2), i(1+g^2), 2g) * eta."""
    g = s * s
    eta = 2.0 / (np.sqrt(s ** 6 + a ** 3) * np.sqrt(s ** 6 + a ** -3))
    return (1.0 - g * g) * eta, 1j * (1.0 + g * g) * eta, 2.0 * g * eta


# --- funzioni ellittiche di Weierstrass per il reticolo quadrato Z + iZ ----------
# (serie rapide di theta1 con nome q = exp(-pi); periodi 1 e i, eta1 = pi, eta2 = -i pi)

_Q = math.exp(-math.pi)


def _theta_all(z):
    v = math.pi * np.asarray(z, dtype=complex)
    th = np.zeros_like(v); d1 = np.zeros_like(v); d2 = np.zeros_like(v); d3 = np.zeros_like(v)
    for n in range(8):
        m = 2 * n + 1
        a = 2.0 * (-1) ** n * _Q ** ((n + 0.5) ** 2)
        sn, cs = np.sin(m * v), np.cos(m * v)
        th += a * sn
        d1 += a * m * cs
        d2 -= a * m * m * sn
        d3 -= a * m ** 3 * cs
    return th, d1, d2, d3


def _zeta_sq(z):
    th, d1, _, _ = _theta_all(z)
    return math.pi * np.asarray(z, dtype=complex) + math.pi * d1 / th


def _wp_sq(z):
    th, d1, d2, _ = _theta_all(z)
    a, b = d1 / th, d2 / th
    return -math.pi - math.pi ** 2 * (b - a * a)


def _wpp_sq(z):
    th, d1, d2, d3 = _theta_all(z)
    a, b, c = d1 / th, d2 / th, d3 / th
    return -math.pi ** 3 * ((c - a * b) - 2.0 * a * (b - a * a))


_E1 = float(_wp_sq(0.5).real)          # e1 = wp(1/2) = 6.8751858...


def _torus_z(p):
    """Quadrato fondamentale [-1/2,1/2]^2 in coordinate polari attorno al punto 0:
    righe dal raggio end_cut fino al bordo, colonne sfasate di mezzo passo."""
    nr, nc = int(p["nr"]), int(p["nc"])
    nc = max(8, -(-nc // 8) * 8)            # multiplo di 8: gli angoli del quadrato sono vertici
    phi = np.arange(nc + 1) * TWO_PI / nc
    rsq = 0.5 / np.maximum(np.abs(np.cos(phi)), np.abs(np.sin(phi)))
    rmin = min(max(p["end_cut"], 0.02), 0.45)
    t = (np.linspace(0.0, 1.0, nr) ** 1.5)[:, None]
    r = rmin + (rsq[None, :] - rmin) * t
    return r * np.exp(1j * phi)[None, :]


# --- costruttore generico a celle rettangolari (Costa, Riemann) ----------------------------
# Il dominio e' diviso in celle rettangolari (semilati hx, hy), ognuna con una griglia polare
# centrata sull'estremita' (foro di raggio e) o su un punto regolare (e = 0, polo). Gli angoli
# dei raggi sono simmetrici rispetto agli assi e includono gli spigoli: i vertici sui lati
# condivisi coincidono e si saldano.

_CELL_CACHE = {}


def _quad_angles(nc, hx, hy):
    m = max(2, nc // 4)
    alpha = math.atan2(hy, hx)
    n1 = min(m - 1, max(1, int(round(m * alpha / (0.5 * math.pi)))))
    q1 = np.linspace(0.0, alpha, n1, endpoint=False)
    q2 = np.linspace(alpha, 0.5 * math.pi, m - n1, endpoint=False)
    B = np.concatenate([q1, q2, [0.5 * math.pi]])
    return np.concatenate([B[:-1], math.pi - B[::-1][:-1], math.pi + B[:-1],
                           TWO_PI - B[::-1][:-1], [TWO_PI]])


def _cell_z(tag, phi_fn, c, e, nr, nc, hx, hy):
    """Griglia (nr, nc+1) della cella centrata in c; anelli a lunghezza d'arco 3D uniforme
    lungo ogni raggio (niente quad a lamella dove la superficie si allarga come 1/distanza)."""
    ph = _quad_angles(nc, hx, hy)
    cs, sn = np.abs(np.cos(ph)), np.abs(np.sin(ph))
    rho = np.minimum(hx / np.maximum(cs, 1e-12), hy / np.maximum(sn, 1e-12))
    nf = 320
    tf = np.linspace(0.0, 1.0, nf) ** 2.5
    rf = e + (rho[None, :] - e) * tf[:, None]
    key = (tag, complex(c), round(e, 9), nc, round(hx, 9), round(hy, 9))
    cum = _CELL_CACHE.get(key)
    if cum is None:
        z = c + rf * np.exp(1j * ph)[None, :]
        X = phi_fn(z).real
        seg = np.linalg.norm(np.diff(X, axis=0), axis=-1)
        cum = np.vstack([np.zeros((1, nc + 1)), np.cumsum(seg, axis=0)])
        if len(_CELL_CACHE) > 48:
            _CELL_CACHE.clear()
        _CELL_CACHE[key] = cum
    out = np.empty((nr, nc + 1))
    u = np.linspace(0.0, 1.0, nr)
    for k in range(nc + 1):
        sk = cum[:, k]
        out[:, k] = np.interp(u * sk[-1], sk, rf[:, k])
    return c + out * np.exp(1j * ph)[None, :]


def _build_cells(p, theta_deg, colors, weld, spec):
    """spec: tag, phi_fn(z)->(...,3) complesso, centers, radii, hx, hy, base (indici delle
    celle per la normalizzazione), mod=(mx,my) periodi per la saldatura, branch_fix."""
    nc = max(8, int(round(int(p["nc"]) / 4.0)) * 4)
    nr = max(8, int(p["nr"]) // 3)
    cells = []
    for c, er in zip(spec["centers"], spec["radii"]):
        z = _cell_z(spec["tag"], spec["phi_fn"], c, er, nr, nc, spec["hx"], spec["hy"])
        cells.append(dict(z=z, Phi=spec["phi_fn"](z), pole=(er == 0.0)))
    if spec.get("branch_fix"):
        # ramo continuo dell'argomento (parte immaginaria di Phi3) tra celle adiacenti
        step = spec["branch_step"]

        def keyof(zz):
            return [(round(float(a), 7), round(float(b), 7)) for a, b in zip(zz.real, zz.imag)]
        seen = {}
        for ci, cell in enumerate(cells):
            zo = cell["z"][-1]
            im = cell["Phi"][-1, :, 2].imag
            if ci > 0:
                sh = [round((seen[kz] - v) / (TWO_PI * step)) for kz, v in zip(keyof(zo), im) if kz in seen]
                if sh:
                    cell["Phi"][..., 2] += 1j * int(np.median(sh)) * TWO_PI * step
            for kz, v in zip(keyof(zo), cell["Phi"][-1, :, 2].imag):
                seen.setdefault(kz, v)
    base = spec["base"]
    allP = np.concatenate([cells[i]["Phi"].reshape(-1, 3) for i in base])
    center, scale = normalization(allP, p["target"])
    verts, rgbas, faces, zkeys = [], [], [], []
    off = 0
    for cell in cells:
        Phi, pole = cell["Phi"], cell["pole"]
        X = (associate(Phi, theta_deg) - center) * scale
        X0 = (Phi.real - center) * scale
        verts.append(_flat(X[:, :-1], pole))
        if colors and p["color_mode"] != "NONE":
            K = gauss_curvature(X0, True, pole)
            sc = color_scalar(p["color_mode"], K, X0)
            rgbas.append(_flat(sc[:, :-1], pole) if sc is not None else None)
        zkeys.append(_flat(cell["z"][:, :-1], pole))
        faces.extend([[i + off for i in q] for q in topology(nr, nc, pole, True)])
        off += len(verts[-1])
    V = np.concatenate(verts)
    zk = np.concatenate(zkeys)
    rgba = None
    if colors and p["color_mode"] != "NONE" and all(r is not None for r in rgbas):
        rgba = scalar_to_rgba(np.concatenate(rgbas), p.get("palette", "RAINBOW"), p.get("palette_rev", False))
    mx, my = spec["mod"] if weld else (None, None)
    re, im = zk.real, zk.imag
    kr = np.round((re % mx if mx else re) * 1e7).astype(np.int64)
    ki = np.round((im % my if my else im) * 1e7).astype(np.int64)
    if mx:
        kr = np.where(kr >= round(mx * 1e7), kr - round(mx * 1e7), kr)
    if my:
        ki = np.where(ki >= round(my * 1e7), ki - round(my * 1e7), ki)
    _, first, inv = np.unique(np.stack([kr, ki], -1), axis=0, return_index=True, return_inverse=True)
    inv = inv.reshape(-1)
    order = np.argsort(first)
    rank = np.empty(len(first), int)
    rank[order] = np.arange(len(first))
    newid = rank[inv]
    keep = np.sort(first)
    V = V[keep]
    if rgba is not None:
        rgba = rgba[keep]
    out = []
    for q in faces:
        qq = list(dict.fromkeys(int(newid[i]) for i in q))
        if len(qq) >= 3:
            out.append(qq)
    return dict(verts=V.astype(np.float32), faces=out, rgba=rgba, wrap=True, always=True,
                topo="cells-%d-%d" % (int(weld), len(spec["centers"])))


def _costa_spec(p):
    e = min(0.67 * max(p["end_cut"], 0.03), 0.24)
    A = math.sqrt(8.0 * math.pi) * _E1
    return dict(tag="costa", phi_fn=lambda z: np.stack(_phi_costa(z), -1),
                centers=(0.0 + 0.0j, 0.5 + 0.0j, 0.0 + 0.5j, 0.5 + 0.5j),
                radii=(e, 0.25 * e, 0.25 * e, 0.0), hx=0.25, hy=0.25, base=(0, 1, 2, 3),
                mod=(1.0, 1.0), branch_fix=True, branch_step=A / (8.0 * _E1))


# --- Riemann: toro rettangolare Z + i tau Z, g = z, dh = dz/w, w^2 = z (z - lam)(z + 1/lam) ---

_RIEM_CACHE = {}


def _theta_q(z, q, N=12):
    v = math.pi * np.asarray(z, dtype=complex)
    th = np.zeros_like(v); d1 = np.zeros_like(v); d2 = np.zeros_like(v)
    for n in range(N):
        m = 2 * n + 1
        a = 2.0 * (-1) ** n * q ** ((n + 0.5) ** 2)
        sn, cs = np.sin(m * v), np.cos(m * v)
        th += a * sn
        d1 += a * m * cs
        d2 -= a * m * m * sn
    return th, d1, d2


def _riemann_consts(tau):
    c = _RIEM_CACHE.get(tau)
    if c is None:
        q = math.exp(-math.pi * tau)
        t1 = sum(2 * (-1) ** n * q ** ((n + .5) ** 2) * (2 * n + 1) for n in range(20))
        t3 = sum(-2 * (-1) ** n * q ** ((n + .5) ** 2) * (2 * n + 1) ** 3 for n in range(20))
        g2 = -math.pi ** 2 * t3 / (3.0 * t1)
        c = dict(q=q, g2=g2)
        z = lambda u: g2 * u + math.pi * _theta_q(u, q)[1] / _theta_q(u, q)[0]
        wp = lambda u: -g2 - math.pi ** 2 * (_theta_q(u, q)[2] / _theta_q(u, q)[0]
                                            - (_theta_q(u, q)[1] / _theta_q(u, q)[0]) ** 2)
        w2 = 0.5 + 0.5j * tau
        e1 = float(np.real(wp(np.array(0.5)))); e2 = float(np.real(wp(np.array(w2))))
        e3 = float(np.real(wp(np.array(0.5j * tau))))
        lam = math.sqrt((e1 - e2) / (e2 - e3))
        c.update(e1=e1, e2=e2, e3=e3, lam=lam, kap=lam / (e1 - e2), w2=w2)
        if len(_RIEM_CACHE) > 16:
            _RIEM_CACHE.clear()
        _RIEM_CACHE[tau] = c
    return c


def _phi_riemann(u, tau):
    c = _riemann_consts(tau)
    q, g2, e1, e2, e3, kap, w2 = c["q"], c["g2"], c["e1"], c["e2"], c["e3"], c["kap"], c["w2"]
    u = np.asarray(u, dtype=complex)

    def zeta(x):
        th, d1, _ = _theta_q(x, q)
        return g2 * x + math.pi * d1 / th
    A = 2.0 * kap ** -1.5 * (-zeta(u + w2) - e2 * u) / ((e2 - e1) * (e2 - e3))
    B = 2.0 * kap ** 0.5 * (-zeta(u) - e2 * u)
    C = 2.0 * kap ** -0.5 * u
    return 0.5 * (A - B), 0.5j * (A + B), C


def _riemann_spec(p):
    tau = round(float(p["tau"]), 6)
    n = int(p.get("periods", 0))
    hx, hy = 0.25, 0.25 * tau
    e = min(0.67 * max(p["end_cut"], 0.03), 0.9 * min(hx, hy))
    base = [(0.0 + 0.0j, e), (0.5 + 0.0j, 0.0), (0.5 + 0.5j * tau, e), (0.5j * tau, 0.0)]
    centers, radii = [], []
    for m in [0] + [s * k for k in range(1, n + 1) for s in (1, -1)]:
        for c, r in base:
            centers.append(c + m)
            radii.append(r)
    return dict(tag="riemann%.6f" % tau, phi_fn=lambda z: np.stack(_phi_riemann(z, tau), -1),
                centers=centers, radii=radii, hx=hx, hy=hy, base=(0, 1, 2, 3),
                mod=(None, tau), branch_fix=False)


def _build_costa(p, theta_deg, colors=True, weld_periodic=False):
    return _build_cells(p, theta_deg, colors, weld_periodic, _costa_spec(p))


# --- Costa-Hoffman-Meeks: superfici di genere k ----------------------------------------------
# Curva M_k: w^(k+1) = z^k (z^2 - 1); g = c/w, f dz = w dz/(z^2 - 1); quindi dh = c dz/(z^2 - 1).
# Estremita' catenoidali in z = +-1, planare in z = infinito, punto regolare in z = 0.
# k = 1 e' la superficie di Costa (stessa curva ellittica, c^2 = 2 pi / e1).
# La sfera z, tagliata sull'asse reale, da' due semipiani; ciascuno si solleva in k+1 copie (fogli
# j) e, con z = wp(u)/e1 del reticolo quadrato, diventa un quadrato [0,1/2]^2 ("tessera") con
# i quattro punti speciali ai vertici. La superficie e' formata da 2(k+1) tessere incollate lungo
# i lati A (1,inf), B (0,1), C (-1,0), D (-inf,-1) della retta reale. Attorno a ciascun punto
# speciale c'e' una cella con griglia polare (come per Costa), che attraversa le 2(k+1) tessere.

_H0 = 1.0 if float(_wp_sq(0.25 + 0.25j).imag) > 0 else -1.0     # semipiano immagine della tessera base
_CHM_CORNERS = {      # nome: (u_angolo, ((direzione, lato), (direzione, lato)))
    "INF": (0j, ((1 + 0j, "A"), (1j, "D"))),
    "P1": (0.5 + 0j, ((-1 + 0j, "A"), (1j, "B"))),
    "M1": (0.5j, ((1 + 0j, "C"), (-1j, "D"))),
    "Z0": (0.5 + 0.5j, ((-1j, "B"), (-1 + 0j, "C"))),
}
_CHM_MID = {"A": 0.25 + 0j, "B": 0.5 + 0.25j, "C": 0.25 + 0.5j, "D": 0.25j}   # punti medi dei lati
_CHM_C0 = 0.25 + 0.25j                                                       # centro della tessera
_CHM_C2 = {}
_CHM_CACHE = {}
_GL16 = np.polynomial.legendre.leggauss(16)
_CHM_RHO_A = 3e-4      # sotto questo raggio (in u) attorno al punto regolare si usa lo sviluppo in serie


def _chm_c2(k):
    """c^2 dalla condizione dei periodi: c^2 = -A/B con A, B integrali su un cerchio attorno a [0,1]."""
    v = _CHM_C2.get(k)
    if v is None:
        N = 800
        th = np.linspace(0.0, TWO_PI, N, endpoint=False)
        z = 0.5 + 0.8 * np.exp(1j * th)
        dz = 0.8j * np.exp(1j * th)
        f = z ** k * (z * z - 1.0)
        ang = np.unwrap(np.angle(f))
        ang = ang - ang[0]
        w = np.abs(f) ** (1.0 / (k + 1)) * np.exp(1j * ang / (k + 1))
        A = np.sum(w * dz / (z * z - 1.0)) * TWO_PI / N
        B = np.sum(dz / (w * (z * z - 1.0))) * TWO_PI / N
        v = float((-A / B).real)
        _CHM_C2[k] = v
    return v


def _chm_neighbor(tile, edge, k):
    hs, j = tile
    jn = j if edge in ("A", "C") else j + int(hs)        # lati B, D: T+_j ~ T-_(j+1)
    return (-hs, jn % (k + 1))


def _chm_z(u, hs):
    """z = wp(u)/e1 sulla tessera con semipiano hs (coniugato se hs non e' il semipiano base)."""
    z = _wp_sq(u) / _E1
    return np.where(hs != _H0, np.conj(z), z)


def _chm_zloc(d, hs):
    """z vicino al punto regolare, d = u - u0: z = -e1 d^2 (coniugato sulle tessere speculari)."""
    z = -_E1 * d * d
    return np.where(hs != _H0, np.conj(z), z)


def _chm_zdz(u, v, hs, up=None):
    """z e dz/ds lungo un cammino con du/ds = v. Se up e' il punto regolare (z = 0), vicino a
    esso si usa z = -e1 d^2 (errore relativo ~d^4): il calcolo numerico di wp perde precisione."""
    z = _wp_sq(u) / _E1
    dz = _wpp_sq(u) / _E1 * v
    if up is not None:
        d = u - up
        near = np.abs(d) < 0.01
        z = np.where(near, -_E1 * d * d, z)
        dz = np.where(near, -2.0 * _E1 * d * v, dz)
    cj = hs != _H0
    return np.where(cj, np.conj(z), z), np.where(cj, np.conj(dz), dz)


def _chm_w(z, hs, jj, k):
    """Ramo di w sulla tessera: argomenti in (0,pi) per hs = +1, (-pi,0) per hs = -1; foglio jj."""
    im = np.copysign(np.abs(z.imag), hs)
    zr = z.real
    a0, a1, a2 = np.arctan2(im, zr), np.arctan2(im, zr - 1.0), np.arctan2(im, zr + 1.0)
    zf = zr + 1j * im
    mag = np.abs(zf) ** (k / (k + 1.0)) * (np.abs(zf - 1.0) * np.abs(zf + 1.0)) ** (1.0 / (k + 1.0))
    return mag * np.exp(1j * ((k * a0 + a1 + a2) / (k + 1.0) + TWO_PI * jj / (k + 1.0)))


def _chm_dphi(z, w, c2):
    q = z * z - 1.0
    return np.stack([0.5 * (w - c2 / w) / q, 0.5j * (w + c2 / w) / q, math.sqrt(c2) / q + 0.0 * w], -1)


def _chm_path_int(u0, u1, hs, jj, k, c2):
    """Integrale di dPhi sul segmento u0 -> u1 (array broadcast), con Gauss-Legendre a 16 punti."""
    x, wgt = _GL16
    s = 0.5 * (x + 1.0)
    out = 0.0
    d = u1 - u0
    for si, wi in zip(s, wgt):
        u = u0 + si * d
        z, dz = _chm_zdz(u, d, hs)
        w = _chm_w(z, hs, jj, k)
        out = out + 0.5 * wi * _chm_dphi(z, w, c2) * dz[..., None]
    return out


def _chm_at_mid(t, e, k, c2):
    """Integrale di dPhi dal centro della tessera t al punto medio del lato e."""
    return _chm_path_int(np.array(_CHM_C0), np.array(_CHM_MID[e]), np.array(t[0]), np.array(float(t[1])), k, c2)


def _chm_tile_consts(k, c2):
    """Costanti K_T (vettore complesso) di ogni tessera: la primitiva e' continua lungo un albero
    di incollamenti; restituisce anche lo scarto massimo (parte reale e immaginaria) dei lati
    non nell'albero: la parte reale deve essere nulla (periodi reali nulli)."""
    tiles = [(hs, j) for hs in (1.0, -1.0) for j in range(k + 1)]
    K = {tiles[0]: np.zeros(3, complex)}
    queue = [tiles[0]]
    bad = badim = 0.0
    while queue:
        t = queue.pop(0)
        for e in "ABCD":
            n = _chm_neighbor(t, e, k)
            here = K[t] + _chm_at_mid(t, e, k, c2)
            if n not in K:
                K[n] = here - _chm_at_mid(n, e, k, c2)
                queue.append(n)
            else:
                mism = here - (K[n] + _chm_at_mid(n, e, k, c2))
                bad = max(bad, float(np.abs(mism.real).max()))
                badim = max(badim, float(np.abs(mism.imag).max()))
    return K, bad, badim


def _chm_angles(m):
    """Angoli dei raggi in un quadrante: simmetrici rispetto alla diagonale (m pari), compresa."""
    h = np.linspace(0.0, 0.25 * math.pi, m // 2 + 1)
    return np.concatenate([h, 0.5 * math.pi - h[::-1][1:]])


def _chm_hermite(s, s0, P0, P1, G0, G1, h):
    """Interpolazione cubica di Hermite di Phi in s (nodi s0, s0+h) con derivate G."""
    t = ((s - s0) / h)[..., None]
    t2, t3 = t * t, t * t * t
    return ((2 * t3 - 3 * t2 + 1) * P0 + (t3 - 2 * t2 + t) * h * G0
            + (-2 * t3 + 3 * t2) * P1 + (t3 - t2) * h * G1)


def _chm_series0(z, w, c2, k):
    """Phi(z) - Phi(0) vicino al punto regolare z = 0 (|z| < 1e-5)."""
    c = math.sqrt(c2)
    zw = z / w
    wz = w * z
    a = 0.5 * (k + 1.0) * (c2 * zw - wz / (2.0 * k + 1.0))
    b = -0.5j * (k + 1.0) * (c2 * zw + wz / (2.0 * k + 1.0))
    return np.stack([a, b, -c * z], -1)


def _chm_cell(name, k, c2, K, e, nr, m):
    """Cella attorno al punto speciale `name`: griglia (nr, C+1) con C = 2(k+1) m colonne.
    Restituisce Phi (nr, C+1, 3), chiavi di saldatura (nr, C+1, 4) e flag polo."""
    up, ((d1, E1), (d2, E2)) = _CHM_CORNERS[name]
    T = 2 * (k + 1)
    seq = []
    cur, ent, ext = (1.0, 0), (d1, E1), (d2, E2)
    for _ in range(T):
        seq.append((cur, ent[0], ext[0], ext[1]))
        cur = _chm_neighbor(cur, ext[1], k)
        ent, ext = ext, ent
    B = _chm_angles(m)[:-1]
    C = T * m
    hs = np.repeat([s[0][0] for s in seq], m)
    jj = np.repeat([float(s[0][1]) for s in seq], m)
    din = np.repeat([s[1] for s in seq], m)
    dout = np.repeat([s[2] for s in seq], m)
    phi = np.tile(B, T)
    dr = np.cos(phi) * din + np.sin(phi) * dout                   # direzione del raggio in u
    rmax = np.minimum(0.25 / np.maximum(np.cos(phi), 1e-12), 0.25 / np.maximum(np.sin(phi), 1e-12))
    pole = e == 0.0
    # primitiva sul bordo esterno: K_T + integrale dal centro della tessera
    uB = up + rmax * dr
    Kt = [K[seq[0][0]]]            # costanti sequenziali: nessuno strappo dentro la cella
    for s in seq[:-1]:
        nx = _chm_neighbor(s[0], s[3], k)
        Kt.append(Kt[-1] + _chm_at_mid(s[0], s[3], k, c2) - _chm_at_mid(nx, s[3], k, c2))
    Kt = np.array(Kt)
    PB = np.repeat(Kt, m, axis=0) + _chm_path_int(np.full(C, _CHM_C0), uB, hs, jj, k, c2)
    N = 160
    s_nodes = np.linspace(0.0, 1.0, N + 1)
    s_mid = 0.5 * (s_nodes[:-1] + s_nodes[1:])
    if pole:
        gam = 0.5 * (k + 1.0)
        tau_a = (_CHM_RHO_A / rmax) ** (1.0 / gam)

        def rho_of(s):
            tau = tau_a + (1.0 - tau_a) * s[:, None]
            return rmax * tau ** gam, rmax * gam * tau ** (gam - 1.0) * (1.0 - tau_a)
    else:
        q = 2.5

        def rho_of(s):
            return e + (rmax - e) * s[:, None] ** q, (rmax - e) * q * s[:, None] ** (q - 1.0) + 0.0 * rmax

    def G_at(s):
        rho, drho = rho_of(s)
        u = up + rho * dr
        z, dz = _chm_zdz(u, dr * drho, hs, up if pole else None)
        w = _chm_w(z, hs, jj, k)
        return _chm_dphi(z, w, c2) * dz[..., None], rho, u, z, w
    Gn, rho_n, _, _, _ = G_at(s_nodes)
    Gm = G_at(s_mid)[0]
    h = 1.0 / N
    inc = (h / 6.0) * (Gn[:-1] + 4.0 * Gm + Gn[1:])
    P = np.empty_like(Gn)
    P[N] = PB
    P[:N] = PB - np.cumsum(inc[::-1], axis=0)[::-1]
    # lunghezza d'arco 3D (theta = 0) lungo ogni raggio
    seg = np.linalg.norm(np.diff(P.real, axis=0), axis=-1)
    cum = np.vstack([np.zeros((1, C)), np.cumsum(seg, axis=0)])
    if pole:
        z_a = _chm_zloc(rho_n[0] * dr, hs)                  # |z| piccolo: z = -e1 delta^2
        w_a = _chm_w(z_a, hs, jj, k)
        Phi0 = (P[0] - _chm_series0(z_a, w_a, c2, k)).mean(axis=0)     # Phi nel punto regolare
        L0 = np.linalg.norm((P[0] - Phi0[None, :]).real, axis=-1)      # lunghezza della parte interna
        cum = cum + L0[None, :]
    Ltot = cum[-1]
    tgt = np.linspace(0.0, 1.0, nr)[:, None] * Ltot[None, :]
    srow = np.empty((nr, C))
    for col in range(C):
        srow[:, col] = np.interp(tgt[:, col], cum[:, col], s_nodes)
    cols = np.arange(C)[None, :]
    idx = np.clip((srow * N).astype(int), 0, N - 1)
    Pr = _chm_hermite(srow, idx * h, P[idx, cols], P[idx + 1, cols], Gn[idx, cols], Gn[idx + 1, cols], h)
    if pole:
        tau = tau_a[None, :] + (1.0 - tau_a[None, :]) * srow
        rho_r = rmax[None, :] * tau ** gam
        inn = tgt < L0[None, :]
        rin = _CHM_RHO_A * (np.where(inn, tgt, 1.0) / L0[None, :]) ** (0.5 * (k + 1.0))
        rin = np.maximum(rin, 1e-12)
        zz = _chm_zloc(rin * dr[None, :], hs[None, :])
        ww = _chm_w(zz, hs[None, :], jj[None, :], k)
        Pin = Phi0[None, None, :] + _chm_series0(zz, ww, c2, k)
        Pr = np.where(inn[..., None], Pin, Pr)
        rho_r = np.where(inn, rin, rho_r)
        Pr[0, :] = Phi0
        rho_r[0, :] = 0.0
    else:
        rho_r = e + (rmax[None, :] - e) * srow ** 2.5
    u = up + rho_r * dr[None, :]
    zv = _chm_z(u, hs[None, :])
    if pole:
        zv = np.where(rho_r < 0.01, _chm_zloc(rho_r * dr[None, :], hs[None, :]), zv)
    wv = _chm_w(zv, hs[None, :], jj[None, :], k)
    Pf = np.concatenate([Pr, Pr[:, :1]], axis=1)
    zf = np.concatenate([zv, zv[:, :1]], axis=1)
    wf = np.concatenate([wv, wv[:, :1]], axis=1)
    return Pf, zf, wf, pole


def _chm_cells(k, e, nr, m):
    """Celle (Phi, z, w, polo) della Costa-Hoffman-Meeks di genere k; le celle non dipendono da theta."""
    key = (k, round(e, 6), nr, m)
    r = _CHM_CACHE.get(key)
    if r is None:
        c2 = _chm_c2(k)
        K = _chm_tile_consts(k, c2)[0]
        r = [_chm_cell(nm, k, c2, K, ee, nr, m) for nm, ee in (("INF", e), ("P1", 0.25 * e), ("M1", 0.25 * e), ("Z0", 0.0))]
        if len(_CHM_CACHE) > 6:
            _CHM_CACHE.clear()
        _CHM_CACHE[key] = r
    return r


def _build_chm(p, theta_deg, colors=True, weld=True):
    """Costa-Hoffman-Meeks: 4 celle polari (estremita' piana, due catenoidali, punto regolare)."""
    k = max(1, min(int(p["genus"]), 8))
    e = min(0.67 * max(p["end_cut"], 0.03), 0.24)
    m = max(4, int(round(int(p["nc"]) / 8.0)) * 2)
    nr = max(8, int(p["nr"]) // 3)
    cells = _chm_cells(k, e, nr, m)
    C = 2 * (k + 1) * m
    center, scale = normalization(np.concatenate([c[0].reshape(-1, 3) for c in cells]), p["target"])
    verts, rgbas, faces, ids = [], [], [], []
    off = 0
    for ci, (Phi, z, w, pole) in enumerate(cells):
        X = (associate(Phi, theta_deg) - center) * scale
        X0 = (Phi.real - center) * scale
        v = _flat(X[:, :-1], pole)
        verts.append(v)
        if colors and p["color_mode"] != "NONE":
            sc = color_scalar(p["color_mode"], gauss_curvature(X0, True, pole), X0)
            rgbas.append(_flat(sc[:, :-1], pole) if sc is not None else None)
        fc = topology(nr, C, pole, True)
        if ci > 0:
            fc = [f[::-1] for f in fc]          # orientamento coerente con la cella dell'estremita' piana
        faces.extend([[i + off for i in f] for f in fc])
        # saldatura: i vertici interni sono propri della cella, quelli dell'ultima riga si
        # identificano per il punto (z, w) della curva
        cid = [("c", ci, i) for i in range(len(v) - C)]
        for j in range(C):
            if weld:
                cid.append((round(float(z[-1, j].real) * 1e6), round(float(z[-1, j].imag) * 1e6),
                            round(float(w[-1, j].real) * 1e6), round(float(w[-1, j].imag) * 1e6)))
            else:
                cid.append(("c", ci, len(v) - C + j))
        ids.extend(cid)
        off += len(v)
    V = np.concatenate(verts)
    rgba = None
    if colors and p["color_mode"] != "NONE" and all(r is not None for r in rgbas):
        rgba = scalar_to_rgba(np.concatenate(rgbas), p.get("palette", "RAINBOW"), p.get("palette_rev", False))
    first, newid = {}, np.empty(len(ids), int)
    keep = []
    for i, kk in enumerate(ids):
        j = first.get(kk)
        if j is None:
            j = first[kk] = len(keep)
            keep.append(i)
        newid[i] = j
    V = V[keep]
    if rgba is not None:
        rgba = rgba[keep]
    out = []
    for q in faces:
        qq = list(dict.fromkeys(int(newid[i]) for i in q))
        if len(qq) >= 3:
            out.append(qq)
    return dict(verts=V.astype(np.float32), faces=out, rgba=rgba, wrap=True, always=True,
                topo="chm-%d-%d" % (int(weld), k))


def _phi_chen_gackstatter(z):
    e1 = _E1
    g2 = 4.0 * e1 * e1
    c = math.sqrt(3.0 * math.pi / (2.0 * g2))
    zt, wp, wpp = _zeta_sq(z), _wp_sq(z), _wpp_sq(z)
    k = 2.0 * math.pi / g2
    p1 = -2.0 * zt - k * wpp + 2.0 * math.pi * z
    p2 = 1j * (-2.0 * zt + k * wpp - 2.0 * math.pi * z)
    p3 = 4.0 * c * wp
    return p1, p2, p3


def _phi_costa(z):
    """Dati di Costa: g = A/wp', f dz = wp dz, A^2 = 8 pi e1^2 (periodi reali nulli)."""
    e1 = _E1
    A = math.sqrt(8.0 * math.pi) * e1
    k = A * A / (32.0 * e1 ** 3)
    zt = _zeta_sq(z)
    S = _zeta_sq(z + 0.5) - _zeta_sq(z + 0.5j) + 2.0 * e1 * z
    p1 = -0.5 * zt + k * S
    p2 = -0.5j * zt - 1j * k * S
    wp = _wp_sq(z)
    ratio = (wp - e1) / (wp + e1)
    ang = np.unwrap(np.unwrap(np.angle(ratio), axis=1), axis=0) if ratio.ndim == 2 else np.angle(ratio)
    L = np.log(np.abs(ratio)) + 1j * ang
    p3 = (A / (8.0 * e1)) * L
    return p1, p2, p3


def domain_phi(p):
    """Griglia (nr, nc+1) del dominio e Phi corrispondente.
    Restituisce dict(Phi, pole, always, at0):
      pole   = la prima riga e' un punto unico (centro del disco)
      always = l'anello si chiude per ogni theta
      at0    = l'anello si chiude per theta = 0 (e pi)"""
    s = p["surface"]
    nr, nc = int(p["nr"]), int(p["nc"])
    t = np.linspace(0.0, 1.0, nr)
    ph = np.linspace(0.0, TWO_PI, nc + 1)
    E = np.exp(1j * ph)[None, :]
    if s == "ENNEPER":
        w = (p["radius"] * t)[:, None] * E
        Phi = _phi_enneper(w, int(p["k"]))
        return dict(Phi=np.stack(Phi, -1), pole=True, always=True, at0=True)
    if s == "BOUR":
        m = max(1, int(p["k"]))
        w = (p["radius"] * t)[:, None] * E
        P1 = 0.5 * (w ** m / m - w ** (m + 2) / (m + 2))
        P2 = 0.5j * (w ** m / m + w ** (m + 2) / (m + 2))
        P3 = w ** (m + 1) / (m + 1)
        return dict(Phi=np.stack([P1, P2, P3], -1), pole=True, always=True, at0=True)
    if s == "RICHMOND":
        m = max(2, int(p["k"]))
        rin = min(max(p["end_cut"], 0.03), 0.9 * p["radius"] / 1.5)
        r = rin * (p["radius"] / rin) ** t
        w = r[:, None] * E
        P1 = 0.5 * (-1.0 / w - w ** (2 * m - 1) / (2 * m - 1))
        P2 = 0.5j * (-1.0 / w + w ** (2 * m - 1) / (2 * m - 1))
        P3 = w ** (m - 1) / (m - 1)
        return dict(Phi=np.stack([P1, P2, P3], -1), pole=False, always=True, at0=True)
    if s == "RIEMANN":      # costruita da _build_cells
        return dict(Phi=np.zeros((2, 2, 3)), pole=False, always=True, at0=True)
    if s == "FREE":
        fz = _compile_expr(p["expr_f"])
        gz = _compile_expr(p["expr_g"])
        w = (p["radius"] * t)[:, None] * E

        def dphi(zeta):
            f, g = fz(zeta), gz(zeta)
            return 0.5 * f * (1.0 - g * g), 0.5j * f * (1.0 + g * g), f * g
        try:
            Phi = np.stack(_phi_radial(w, dphi), -1)
        except (ValueError, ArithmeticError, TypeError) as e:
            raise ValueError(_tr("calculation error: %s") % e)
        if not np.isfinite(Phi).all():
            raise ValueError(_tr("f or g not finite in the disk |z| < %.3g (singularity or invalid branch)")
                             % p["radius"])
        return dict(Phi=Phi, pole=True, always=True, at0=True,
                    warn=_free_warning(fz, gz, p["radius"]))
    if s == "JORGE_MEEKS":
        w = (min(p["radius"], 0.97) * t)[:, None] * E
        Phi = _phi_jorge_meeks(w, int(p["k"]))
        return dict(Phi=np.stack(Phi, -1), pole=True, always=True, at0=True)
    if s == "SADDLE":
        n = max(2, int(p["k"]))
        c = math.cos(p["spread"] * 0.5 * math.pi)
        R = min(p["rho"], 0.9995)
        r = R * np.sin(0.5 * math.pi * t)
        # colonne sfasate di mezzo passo: nessuna cade su un polo
        ph2 = (np.arange(nc + 1) + 0.5) * TWO_PI / nc
        w = r[:, None] * np.exp(1j * ph2)[None, :]
        Phi = _phi_radial(w, lambda z: _dphi_saddle(z, n, c))
        return dict(Phi=np.stack(Phi, -1), pole=True, always=True, at0=True)
    if s == "SCHWARZ_H":
        a = p["a_h"]
        rho = p["hfrac"] * math.sqrt(a)
        w = (rho * t)[:, None] * E
        Phi = _phi_radial(w, lambda z: _dphi_schwarz_h(z, a))
        return dict(Phi=np.stack(Phi, -1), pole=True, always=True, at0=True)
    if s == "CHEN_GACK":
        z = _torus_z(p)
        return dict(Phi=np.stack(_phi_chen_gackstatter(z), -1), pole=False, always=True, at0=True)
    if s in ("COSTA", "COSTA_HM"):      # la geometria di Costa e' costruita da _build_costa (4 celle)
        return dict(Phi=np.zeros((2, 2, 3)), pole=False, always=True, at0=True)
    if s == "SCHERK":
        r = min(p["radius"], 0.999) * np.sin(0.5 * math.pi * t)
        w = r[:, None] * E
        return dict(Phi=np.stack(_phi_scherk(w), -1), pole=True, always=True, at0=True)
    if s == "CATENOID":
        rho = np.linspace(-p["h"], p["h"], nr)
        phi = np.linspace(0.0, TWO_PI * p["turns"], nc + 1)
        lw = rho[:, None] + 1j * phi[None, :]
        return dict(Phi=np.stack(_phi_catenoid(lw), -1), pole=False,
                    always=False, at0=abs(p["turns"] - 1.0) < 1e-9)
    if s == "HENNEBERG":
        rho = np.linspace(-p["h"], p["h"], nr)
        z = np.exp(rho[:, None] + 1j * ph[None, :])
        return dict(Phi=np.stack(_phi_henneberg(z), -1), pole=False, always=True, at0=True)
    if s == "CATALAN":
        u = np.linspace(-p["width_u"] * math.pi, p["width_u"] * math.pi, nr)
        v = np.linspace(-p["half_v"], p["half_v"], nc + 1)
        w = u[:, None] + 1j * v[None, :]
        return dict(Phi=np.stack(_phi_catalan(w), -1), pole=False, always=False, at0=False)
    raise ValueError(s)


def associate(Phi, theta_deg):
    return (np.exp(1j * math.radians(theta_deg)) * Phi).real


def normalization(Phi, target, core=None):
    """Centro e scala dal bounding box a theta=0 (solo le righe 'core' se indicate,
    per le superfici con estremita' infinite)."""
    X0 = (Phi[core] if core is not None else Phi).real.reshape(-1, 3)
    lo, hi = X0.min(axis=0), X0.max(axis=0)
    ext = float((hi - lo).max())
    scale = target / ext if ext > 0 else 1.0
    return 0.5 * (lo + hi), scale


def gauss_curvature(X, periodic, pole):
    """K da differenze finite sulla griglia (nr, nc+1, 3). Invariante per
    la famiglia associata (isometrica): si calcola una volta a theta=0."""
    if periodic:
        Xc = X[:, :-1]
        Xp = np.concatenate([Xc[:, -2:], Xc, Xc[:, :2]], axis=1)
    else:
        Xp = X
    Xu = np.gradient(Xp, axis=0, edge_order=2)
    Xv = np.gradient(Xp, axis=1, edge_order=2)
    Xuu = np.gradient(Xu, axis=0, edge_order=2)
    Xuv = np.gradient(Xu, axis=1, edge_order=2)
    Xvv = np.gradient(Xv, axis=1, edge_order=2)
    n = np.cross(Xu, Xv)
    nn = np.linalg.norm(n, axis=-1, keepdims=True)
    n = n / np.where(nn > 0, nn, 1.0)
    E = (Xu * Xu).sum(-1)
    F = (Xu * Xv).sum(-1)
    G = (Xv * Xv).sum(-1)
    L = (Xuu * n).sum(-1)
    M = (Xuv * n).sum(-1)
    N = (Xvv * n).sum(-1)
    with np.errstate(divide="ignore", invalid="ignore"):
        K = (L * N - M * M) / (E * G - F * F)
    if periodic:
        K = K[:, 2:-2]
        K = np.concatenate([K, K[:, :1]], axis=1)
    if pole:
        K[0, :] = K[1, :]
    return np.nan_to_num(K, nan=0.0, posinf=0.0, neginf=0.0)


def _hex_lin(hexes):
    """Colori sRGB '#rrggbb' -> lineari (gli attributi colore di Blender sono lineari)."""
    out = []
    for h in hexes:
        c = np.array([int(h[i:i + 2], 16) / 255.0 for i in (1, 3, 5)])
        out.append(np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4))
    return np.array(out)


# Palette: id -> (etichetta, descrizione, posizioni, colori lineari).
# "RAINBOW" e' quella storica (valori lineari diretti); le altre sono definite in sRGB.
def _pal(pid, label, desc, hexes, ts=None):
    n = len(hexes)
    return (pid, label, desc, np.linspace(0.0, 1.0, n) if ts is None else np.array(ts, float), _hex_lin(hexes))


PALETTES = [
    ("RAINBOW", "Rainbow (default)", "Blue, cyan, yellow, red: the original scale",
     np.array([0.0, 0.33, 0.66, 1.0]),
     np.array([[0.04, 0.08, 0.55], [0.0, 0.62, 0.70], [0.95, 0.85, 0.10], [0.80, 0.10, 0.05]])),
    _pal("LOGO", "Logo (teal - orange)", "The logo colors: teal, cream, orange",
         ["#1F4F5C", "#4FB7B3", "#F1E9D6", "#F2A65A", "#B4501F"], [0.0, 0.30, 0.55, 0.78, 1.0]),
    _pal("VIRIDIS", "Viridis", "Perceptually uniform, readable in grayscale too",
         ["#440154", "#3B528B", "#21908C", "#5DC863", "#FDE725"]),
    _pal("MAGMA", "Magma", "From black to purple, pink and cream",
         ["#000004", "#3B0F70", "#8C2981", "#DE4968", "#FE9F6D", "#FCFDBF"]),
    _pal("COOLWARM", "Blue - red", "Diverging: blue, light gray, red",
         ["#3B4CC0", "#8DB0FE", "#DDDDDD", "#F4987A", "#B40426"]),
    _pal("OCEAN", "Ocean", "From deep blue to sea-foam white",
         ["#0B1F3A", "#1B5E8C", "#3AA6B9", "#A5DCE0", "#F2F7F2"]),
    _pal("EARTH", "Earth", "From dark brown to light sand",
         ["#2B1B12", "#6B4A2B", "#B9803F", "#E9C98B", "#FAF3E0"]),
    _pal("GREY", "Grays", "Grayscale, useful as a base for materials",
         ["#101418", "#4A515C", "#8B929D", "#C9CED6", "#F4F6F8"]),
]
_PAL = {p[0]: p for p in PALETTES}


def scalar_to_rgba(t, palette="RAINBOW", reverse=False):
    t = np.clip(t, 0.0, 1.0)
    if reverse:
        t = 1.0 - t
    _id, _l, _d, ts, cs = _PAL.get(palette, _PAL["RAINBOW"])
    rgba = np.ones(t.shape + (4,))
    for c in range(3):
        rgba[..., c] = np.interp(t, ts, cs[:, c])
    return rgba


def color_scalar(mode, K, X0):
    if mode == "GAUSS":
        v = np.log10(np.abs(K) + 1e-12)
        lo, hi = np.percentile(v, 2), np.percentile(v, 98)
        return (v - lo) / (hi - lo) if hi > lo else np.zeros_like(v)
    if mode == "HEIGHT":
        z = X0[..., 2]
        return (z - z.min()) / (z.max() - z.min() + 1e-12)
    return None


def _flat(A, pole):
    if pole:
        return np.concatenate([A[0, 0][None], A[1:].reshape((-1,) + A.shape[2:])])
    return A.reshape((-1,) + A.shape[2:])


def _weld_last_row(verts, faces, rgba, nr, C):
    """Chen-Gackstatter: i lati opposti del quadrato fondamentale coincidono nello spazio.
    Salda i vertici dell'ultima riga che cadono nello stesso punto (4 angoli compresi)."""
    base = (nr - 1) * C
    last = verts[base:base + C].astype(np.float64)
    scale = max(float(np.ptp(verts, axis=0).max()), 1e-12)
    key = np.round(last / (scale * 1e-6)).astype(np.int64)
    seen, remap = {}, np.arange(len(verts))
    for j in range(C):
        remap[base + j] = seen.setdefault(tuple(key[j]), base + j)
    faces = [[int(remap[i]) for i in f] for f in faces]
    faces = [f for f in faces if len(set(f)) == len(f)]
    used = np.unique(np.concatenate([np.asarray(f) for f in faces]))
    nm = np.full(len(verts), -1, int)
    nm[used] = np.arange(len(used))
    faces = [[int(nm[i]) for i in f] for f in faces]
    return verts[used], faces, (rgba[used] if rgba is not None else None)


def topology(nr, C, pole, wrap):
    if pole:
        idx = np.empty((nr, C), int)
        idx[0, :] = 0
        idx[1:, :] = 1 + np.arange((nr - 1) * C).reshape(nr - 1, C)
    else:
        idx = np.arange(nr * C).reshape(nr, C)
    jmax = C if wrap else C - 1
    j = np.arange(jmax)
    j1 = (j + 1) % C
    i0 = 1 if pole else 0
    faces = []
    if nr - 1 > i0:
        ii = np.arange(i0, nr - 1)
        a = idx[np.ix_(ii, j)]
        b = idx[np.ix_(ii, j1)]
        c = idx[np.ix_(ii + 1, j1)]
        d = idx[np.ix_(ii + 1, j)]
        faces = np.stack([a, b, c, d], -1).reshape(-1, 4).tolist()
    if pole:
        tri = np.stack([np.zeros(jmax, int), idx[1, j1], idx[1, j]], -1).tolist()
        faces = tri + faces
    return faces


def stack_translations(verts, faces, rgba, offsets):
    """Copie traslate del pezzo base (le copie si toccano lungo le rette verticali di Scherk)."""
    nv = len(verts)
    allv = [verts]
    allf = [faces]
    allc = [rgba] if rgba is not None else None
    for i, off in enumerate(offsets, start=1):
        allv.append((verts + np.asarray(off, dtype=np.float32)).astype(np.float32))
        allf.append([[j + i * nv for j in f] for f in faces])
        if allc is not None:
            allc.append(rgba)
    return (np.concatenate(allv), [f for fs in allf for f in fs],
            np.concatenate(allc) if allc is not None else None, 1 + len(offsets))


def stack_reflections(verts, faces, rgba, cp, cm, copies):
    """Completamento per riflessione sui piani orizzontali z = const dove il pezzo
    termina (torre a theta = 0). Aggiunge `copies` fasce sopra e sotto."""
    H = cp - cm
    bands = []
    for sign, p0, dp in ((1, cp, H), (-1, cm, -H)):
        s, t, plane = 1.0, 0.0, p0
        for _ in range(copies):
            s, t = -s, 2.0 * plane - t
            bands.append((s, t))
            plane += dp
    nv = len(verts)
    V = [verts]
    F = list(faces)
    C = [rgba] if rgba is not None else None
    for k, (s, t) in enumerate(bands, start=1):
        v = verts.copy()
        v[:, 2] = s * verts[:, 2] + t
        V.append(v)
        off = k * nv
        if s > 0:
            F += [[i + off for i in f] for f in faces]
        else:
            F += [[i + off for i in f[::-1]] for f in faces]
        if C is not None:
            C.append(rgba)
    return (np.concatenate(V), F, (np.concatenate(C) if C is not None else None), len(bands) + 1)


def _clip_plan(V, F, c, r):
    """Taglio esatto con una sfera: i poligoni che la attraversano sono tagliati sugli spigoli
    (Sutherland-Hodgman), i vertici nuovi stanno sulla sfera. Restituisce il 'piano' del taglio
    (vertici vecchi usati, spigoli di intersezione con parametro t, facce), riusabile nei
    fotogrammi del morph per avere topologia costante."""
    d = np.linalg.norm(V - c, axis=1)
    inside = d <= r
    newv, newkey, faces_t = [], {}, []

    def cross(i, j):                      # i dentro, j fuori; ritorna indice del vertice nuovo
        key = (min(i, j), max(i, j))
        if key in newkey:
            return newkey[key]
        p, q = V[i] - c, V[j] - V[i]
        A, B, C_ = q @ q, 2 * (p @ q), p @ p - r * r
        disc = max(B * B - 4 * A * C_, 0.0)
        t = (-B + math.sqrt(disc)) / (2 * A) if A > 0 else 0.0
        t = min(max(t, 0.0), 1.0)
        tc = t if i == key[0] else 1.0 - t        # parametro rispetto al primo estremo della chiave
        newkey[key] = ("n", len(newv))
        newv.append((key[0], key[1], tc))
        return newkey[key]

    for f in F:
        f = list(map(int, f))
        n = len(f)
        if inside[f].all():
            faces_t.append([("o", i) for i in f])
            continue
        if not inside[f].any():
            continue
        poly = []
        for t_ in range(n):
            a_, b_ = f[t_], f[(t_ + 1) % n]
            if inside[a_]:
                poly.append(("o", a_))
            if inside[a_] != inside[b_]:
                poly.append(cross(a_, b_) if inside[a_] else cross(b_, a_))
        if len(poly) >= 3:
            faces_t.append(poly)
    if not faces_t:
        return None
    used = sorted({i for fc in faces_t for k, i in fc if k == "o"})
    omap = {v: n_ for n_, v in enumerate(used)}
    nold = len(used)
    faces = [[omap[i] if k == "o" else nold + i for k, i in fc] for fc in faces_t]
    # vertici nuovi non referenziati non esistono (si creano solo se usati); ricompatta comunque
    return dict(old=np.array(used, np.int64), ab=np.array([(a, b) for a, b, _ in newv], np.int64).reshape(-1, 2),
                t=np.array([t for _, _, t in newv], np.float64), faces=faces)


def _clip_apply(plan, V, rgba):
    old, ab, t = plan["old"], plan["ab"], plan["t"]
    if len(t):
        nv = V[ab[:, 0]] + (V[ab[:, 1]] - V[ab[:, 0]]) * t[:, None]
        out = np.vstack([V[old], nv])
    else:
        out = V[old]
    col = None
    if rgba is not None:
        rgba = np.asarray(rgba)
        col = np.vstack([rgba[old], rgba[ab[:, 0]] * (1 - t)[:, None] + rgba[ab[:, 1]] * t[:, None]]) if len(t) else rgba[old]
    return out.astype(np.float32), col


def _clip_geo(geo, frac, plan=None):
    V = np.asarray(geo["verts"], dtype=np.float64)
    if plan is None:
        c = 0.5 * (V.max(0) + V.min(0))
        r = float(frac) * 0.5 * float(np.ptp(V, axis=0).max())
        plan = _clip_plan(V, geo["faces"], c, r)
        if plan is None:
            return geo, None
    out = dict(geo)
    out["verts"], out["rgba"] = _clip_apply(plan, V, geo.get("rgba"))
    out["faces"] = plan["faces"]
    out["topo"] = geo["topo"] + "c%d-%d" % (len(plan["old"]), len(plan["t"]))
    return out, plan


def build(p, theta_deg, wrap=None, colors=True, copies=None, keep=None):
    """Geometria completa, con ritaglio sferico opzionale. Restituisce dict(verts, faces, rgba, wrap, topo)."""
    geo = _build_inner(p, theta_deg, wrap, colors, copies)
    if p.get("clip"):
        geo, mask = _clip_geo(geo, p.get("clip_radius", 0.8), keep)
        if mask is None:
            geo = dict(geo)
            geo["warn"] = "Sphere clip removed the whole surface; raise Clip radius"
        else:
            geo["keep"] = mask
    return geo


def _build_inner(p, theta_deg, wrap=None, colors=True, copies=None):
    """Geometria completa senza ritaglio."""
    if p["surface"] == "COSTA_HM":
        weld = wrap is None and abs(math.sin(math.radians(theta_deg))) < 1e-9
        return _build_chm(p, theta_deg, colors, weld)
    if p["surface"] in ("COSTA", "RIEMANN"):
        # wrap non None => chiamata dal bake: topologia costante, nessuna saldatura periodica
        weld = wrap is None and abs(math.sin(math.radians(theta_deg))) < 1e-9
        spec = _costa_spec(p) if p["surface"] == "COSTA" else _riemann_spec(p)
        return _build_cells(p, theta_deg, colors, weld, spec)
    dom = domain_phi(p)
    Phi = dom["Phi"]
    pole = dom["pole"]
    wrap_given = wrap is not None           # bake/morph: topologia costante, nessuna saldatura
    if wrap is None:
        wrap = dom["always"] or (dom["at0"] and abs(math.sin(math.radians(theta_deg))) < 1e-9)
    center, scale = normalization(Phi, p["target"], dom.get("core"))
    X = (associate(Phi, theta_deg) - center) * scale
    nr = X.shape[0]
    Xu = X[:, :-1] if wrap else X
    verts = _flat(Xu, pole)
    rgba = None
    if colors and p["color_mode"] != "NONE":
        X0 = (Phi.real - center) * scale
        K = gauss_curvature(X0, dom["at0"], pole)
        s = color_scalar(p["color_mode"], K, X0)
        if s is not None:
            sc = s[:, :-1] if wrap else s
            rgba = scalar_to_rgba(_flat(sc, pole), p.get("palette", "RAINBOW"), p.get("palette_rev", False))
    faces = topology(nr, Xu.shape[1], pole, wrap)
    verts = verts.astype(np.float32)
    if dom.get("hole") is not None:
        hk = _flat(dom["hole"][:, :-1] if wrap else dom["hole"], pole)
        faces = [f for f in faces if not all(hk[i] for i in f)]
        used = np.unique(np.concatenate([np.asarray(f) for f in faces]))
        remap = np.full(len(verts), -1, int)
        remap[used] = np.arange(len(used))
        faces = [[int(remap[i]) for i in f] for f in faces]
        verts = verts[used]
        if rgba is not None:
            rgba = rgba[used]
    cg_weld = False
    if (p["surface"] == "CHEN_GACK" and wrap and not wrap_given and not pole and abs(math.sin(math.radians(theta_deg))) < 1e-9
            and dom.get("hole") is None):
        verts, faces, rgba = _weld_last_row(verts, faces, rgba, nr, Xu.shape[1])
        cg_weld = True
    nbands = 1
    ncop = p.get("copies", 0) if copies is None else copies
    if (p["surface"] == "SADDLE" and ncop > 0 and wrap
            and abs(((theta_deg + 180.0) % 360.0) - 180.0) < 1e-6):
        zl = Xu[-1, :, 2]
        pos, neg = zl[zl > 0], zl[zl < 0]
        if len(pos) and len(neg):
            verts, faces, rgba, nbands = stack_reflections(
                verts, faces, rgba, float(np.median(pos)), float(np.median(neg)), int(ncop))
    ntile = int(p.get("tiles", 0)) if copies is None else 0
    if p["surface"] == "SCHERK" and ntile > 0 and abs(math.sin(math.radians(theta_deg))) < 1e-9 \
            and math.cos(math.radians(theta_deg)) > 0:
        # la superficie completa sta sopra le caselle "nere" della scacchiera: copie traslate
        # di (k pi, m pi) con k + m pari, coerenti con la sua simmetria
        offs = [(math.pi * k * scale, math.pi * m * scale, 0.0)
                for k in range(-ntile, ntile + 1) for m in range(-ntile, ntile + 1)
                if (k + m) % 2 == 0 and (k, m) != (0, 0)]
        verts, faces, rgba, nbands = stack_translations(verts, faces, rgba, offs)
    return dict(verts=verts, faces=faces, rgba=rgba, wrap=wrap, always=dom["always"],
                topo="%d-%d" % (int(wrap), nbands) + ("w" if cg_weld else ""), warn=dom.get("warn"))


# ----------------------------------------------------------------------------
#  BLENDER
# ----------------------------------------------------------------------------

if _HAS_BPY:

    def _params(pr):
        return dict(surface=pr.surface, k=pr.k, genus=pr.genus, radius=pr.radius, h=pr.h,
                    turns=pr.turns, width_u=pr.width_u, half_v=pr.half_v,
                    nr=pr.res_r, nc=pr.res_phi, target=pr.target_size,
                    color_mode=pr.color_mode, spread=pr.spread, rho=pr.rho,
                    a_h=pr.a_h, hfrac=pr.hfrac, copies=pr.copies, end_cut=pr.end_cut,
                    tau=pr.tau, periods=pr.periods, tiles=pr.tiles,
                    expr_f=pr.expr_f, expr_g=pr.expr_g,
                    palette=pr.palette, palette_rev=pr.palette_rev,
                    clip=pr.clip, clip_radius=pr.clip_radius)

    def _signature(p):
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

    def _set_material(mesh, pr):
        mat = _material_sides() if pr.color_mode == "TWOSIDE" else _material()
        if len(mesh.materials):
            mesh.materials[0] = mat
        else:
            mesh.materials.append(mat)
        if pr.color_mode == "TWOSIDE":
            _sync_sides(pr)

    def _sides_update(self, context):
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

    def _fcurves(idblock):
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

    def _fill_mesh(mesh, geo):
        mesh.clear_geometry()
        mesh.from_pydata(geo["verts"].tolist(), [], geo["faces"])
        try:
            mesh.polygons.foreach_set("use_smooth", [True] * len(mesh.polygons))
        except Exception:
            pass
        mesh.update()
        _set_colors(mesh, geo["rgba"])

    _THK = "Weierstrass Thickness"

    def _sync_thickness(obj, pr):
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

    def _thickness_update(self, context):
        obj = bpy.data.objects.get(self.obj_name)
        if obj is not None and obj.type == 'MESH' and "wei_sig" in obj:
            _sync_thickness(obj, self)

    def _apply(obj, pr):
        p = _params(pr)
        sig = _signature(p)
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
            _fill_mesh(mesh, geo)
            obj["wei_sig"] = sig
            obj["wei_topo"] = geo["topo"]
            _set_material(mesh, pr)
        _sync_thickness(obj, pr)

    def _live(self, context):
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

    class WEI_Props(bpy.types.PropertyGroup):
        surface: EnumProperty(name="Surface", description="Minimal surface to generate", items=SURFACES, default="ENNEPER", update=_live)
        angle: FloatProperty(name="Angle θ (°)", description="Associate family angle: 0 = base surface, 90 = conjugate",
                             default=0.0, min=-360.0, max=720.0, update=_live)
        k: IntProperty(name="k", description="Number of lobes / ends", default=1, min=1, max=10, update=_live)
        genus: IntProperty(name="Genus", description="Genus k of the Costa-Hoffman-Meeks surface (number of handles); 1 is the Costa surface", default=2, min=1, max=8, update=_live)
        radius: FloatProperty(name="Domain radius", description="Radius of the domain disk in the parameter plane (larger = a bigger portion of the surface)", default=1.2, min=0.1, max=3.0, update=_live)
        h: FloatProperty(name="Half-height (ln r)", description="Half-range of the parameter ln r: how far the surface extends (catenoid, Henneberg)", default=1.2, min=0.2, max=3.0, update=_live)
        turns: FloatProperty(name="Turns", description="Turns of the helicoid", default=1.0, min=0.25, max=6.0, update=_live)
        width_u: FloatProperty(name="Width u (×π)", description="Width of the Catalan strip along u, in multiples of π", default=2.0, min=0.5, max=8.0, update=_live)
        half_v: FloatProperty(name="Half-height v", description="Half-height of the Catalan strip along v", default=2.0, min=0.5, max=4.0, update=_live)
        res_r: IntProperty(name="Radial resolution", description="Number of mesh rows (radial, or along the first parameter)", default=96, min=8, max=600, update=_live)
        res_phi: IntProperty(name="Angular resolution", description="Number of mesh columns around the surface", default=128, min=8, max=800, update=_live)
        target_size: FloatProperty(name="Size", description="Overall size of the generated surface, in Blender units", default=2.0, min=0.1, max=100.0, update=_live)
        color_mode: EnumProperty(name="Color", description="How the surface is colored", default="GAUSS", update=_live, items=[
            ("GAUSS", "Gaussian curvature", "Color from |K| (log scale, invariant along the family)"),
            ("HEIGHT", "Height (Z)", "Color from the Z coordinate"),
            ("TWOSIDE", "Two sides (A/B)", "One color for each side of the surface: A on the normal side, B on the opposite side"),
            ("NONE", "None", "No color mapping")])
        side_a: FloatVectorProperty(name="Side A", description="Color of side A, the side the normal points to", subtype='COLOR', size=3, min=0.0, max=1.0,
                                    default=tuple(float(x) for x in _hex_lin(["#F2A65A"])[0]), update=_sides_update)
        side_b: FloatVectorProperty(name="Side B", description="Color of side B, the opposite side", subtype='COLOR', size=3, min=0.0, max=1.0,
                                    default=tuple(float(x) for x in _hex_lin(["#4FB7B3"])[0]), update=_sides_update)
        palette: EnumProperty(name="Palette", description="Color scale used for curvature or height",
                              default="RAINBOW", update=_live,
                              items=[(p[0], p[1], p[2]) for p in PALETTES])
        palette_rev: BoolProperty(name="Invert", description="Reverses the color scale", default=False, update=_live)
        live: BoolProperty(name="Update in real time", description="Regenerate the surface as soon as a parameter changes", default=True)
        obj_name: StringProperty(default="")
        spread: FloatProperty(name="End spread", description="1 = equally spaced ends (regular Karcher tower); smaller values bring the ends together in pairs",
                              default=1.0, min=0.05, max=1.0, update=_live)
        rho: FloatProperty(name="Disk radius", description="Closer to 1 = longer wings and a more accurate edge",
                           default=0.999, min=0.5, max=0.9995, update=_live)
        copies: IntProperty(name="Reflected copies", description="Bands added above and below (only at θ = 0°)",
                            default=0, min=0, max=4, update=_live)
        a_h: FloatProperty(name="Parameter a", description="Schwarz H family (0 < a < 1; as a→1 it tends to the tower with k=3)",
                           default=0.5, min=0.05, max=0.95, update=_live)
        hfrac: FloatProperty(name="Patch extent", description="Fraction of the fundamental domain covered by the patch (closer to 1 = larger piece)", default=0.98, min=0.2, max=0.999, update=_live)
        tau: FloatProperty(name="τ (lattice)", description="Period ratio of the Riemann torus: changes the spacing and shape of the necks",
                           default=1.0, min=0.4, max=2.5, update=_live)
        expr_f: StringProperty(name="f(z)", description="Holomorphic function f (variable z; allowed: + - * / ^ ( ), pi, e, i, sin, cos, exp, log, sqrt ...)",
                               default="1", update=_live)
        expr_g: StringProperty(name="g(z)", description="Gauss map g (holomorphic or meromorphic)",
                               default="z", update=_live)
        status: StringProperty(name="Status", description="Messages and warnings from the last generation", default="")
        tiles: IntProperty(name="Repeats (tiling)", description="Copies of the Scherk piece around the central one (only at θ = 0°)",
                           default=0, min=0, max=3, update=_live)
        periods: IntProperty(name="Repeated periods", description="Periods added on each side along the translation (Riemann)",
                             default=1, min=0, max=4, update=_live)
        end_cut: FloatProperty(name="End cut", description="Radius of the hole around the ends (Costa, Costa-Hoffman-Meeks, Chen-Gackstatter)",
                               default=0.3, min=0.03, max=0.37, update=_live)
        clip: BoolProperty(name="Clip with a sphere", description="Cut the parts of the surface outside a sphere (useful for surfaces that extend to infinity)",
                           default=False, update=_live)
        clip_radius: FloatProperty(name="Clip radius", description="Radius of the clipping sphere, as a fraction of the half-size of the surface",
                                   default=0.8, min=0.1, max=1.5, update=_live)
        thickness: FloatProperty(name="Thickness", description="Turns the surface into a shell with this thickness (a Solidify modifier, as a fraction of the object size); 0 = off",
                                 default=0.0, min=0.0, max=0.5, update=_thickness_update)
        morph_start: FloatProperty(name="From (°)", description="Starting angle θ of the morph", default=0.0, min=-360.0, max=720.0)
        morph_end: FloatProperty(name="To (°)", description="Final angle θ of the morph", default=90.0, min=-360.0, max=720.0)
        morph_steps: IntProperty(name="Steps", description="Number of shape keys (angles sampled between start and end)", default=24, min=2, max=120)
        morph_frames: IntProperty(name="Frames", description="Length of the animation on the timeline, in frames", default=120, min=2, max=10000)

    class WEI_OT_generate(bpy.types.Operator):
        bl_idname = "wei.generate"
        bl_label = "Generate"
        bl_description = "Generates the selected surface as a new mesh object"
        bl_options = {'REGISTER', 'UNDO'}

        def execute(self, context):
            pr = context.scene.wei_props
            p = _params(pr)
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
            _fill_mesh(mesh, geo)
            _set_material(mesh, pr)
            obj["wei_sig"] = _signature(p)
            obj["wei_topo"] = geo["topo"]
            _sync_thickness(obj, pr)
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
                self.report({'WARNING'}, _tr_rpt("No surface to animate: press Generate first."))
                return {'CANCELLED'}
            p = _params(pr)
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
            _fill_mesh(mesh, geos[0])
            obj["wei_sig"] = _signature(p)
            obj["wei_topo"] = geos[0]["topo"]
            _sync_thickness(obj, pr)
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
            for fc in _fcurves(mesh.shape_keys):
                for kp in fc.keyframe_points:
                    kp.interpolation = 'LINEAR'
            context.scene.frame_end = max(context.scene.frame_end, int(fr[-1]))
            self.report({'INFO'}, _tr_rpt("Morph created: %d steps over %d frames") % (n, pr.morph_frames))
            return {'FINISHED'}

    # chiavi esportate: (proprieta', tipo). Lo schema e' comune alla serie di plug-in.
    _EXPORT_KEYS = ("surface", "angle", "k", "genus", "radius", "h", "turns", "width_u", "half_v", "spread", "rho",
                    "copies", "a_h", "hfrac", "tau", "periods", "tiles", "end_cut", "expr_f", "expr_g",
                    "res_r", "res_phi", "target_size", "color_mode", "palette", "palette_rev", "side_a", "side_b",
                    "clip", "clip_radius", "thickness")

    def _addon_version():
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
            raise ValueError(_tr("unrecognized file (different format)"))
        if data.get("addon") != "weierstrass":
            raise ValueError(_tr("the file belongs to another add-on (%s)") % data.get("addon"))
        src = data.get("params")
        if not isinstance(src, dict):
            raise ValueError(_tr("file has no parameters"))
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
                    warns.append(_tr("%s: invalid value (%r)") % (k, src[k]))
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
                self.report({'ERROR'}, _tr_rpt("Write failed: %s") % e)
                return {'CANCELLED'}
            self.report({'INFO'}, _tr_rpt("Parameters saved: %s") % os.path.basename(self.filepath))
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
                self.report({'WARNING'}, _tr_rpt("Import failed: %s") % e)
                return {'CANCELLED'}
            for w in warns:
                self.report({'WARNING'}, w)
            res = bpy.ops.wei.generate()
            if 'FINISHED' in res:
                self.report({'INFO'}, _tr_rpt("Imported %d parameters") % n)
            return res

    class WEI_OT_apply_preset(bpy.types.Operator):
        bl_idname = "wei.apply_preset"
        bl_label = "Preset gallery"
        bl_description = "Sets the parameters of a known surface and generates it"
        bl_options = {'REGISTER', 'UNDO'}
        preset: EnumProperty(items=[None if p is None else (p[0], p[1], _SURF_DESC[p[2]]) for p in PRESETS])

        def execute(self, context):
            pr = context.scene.wei_props
            spec = next((p for p in PRESETS if p is not None and p[0] == self.preset), None)
            if spec is None:
                return {'CANCELLED'}
            _id, label, surface, vals = spec
            live = pr.live
            pr.live = False
            for n in _PRESET_RESET:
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

    _FREE_PRESETS = [
        ("ENNEPER", "Enneper", "f = 1, g = z", ("1", "z", 1.2)),
        ("ENNEPER3", "Enneper, 3 lobes", "f = 1, g = z^2", ("1", "z^2", 1.0)),
        ("BOUR", "Bour", "f = z, g = z", ("z", "z", 1.2)),
        ("SCHERK", "Scherk (patch)", "f = 4/(1-z^4), g = z", ("4/(1-z^4)", "z", 0.98)),
        ("JM3", "Jorge-Meeks 3-noid", "f = 1/(z^3-1)^2, g = z^2", ("1/(z^3-1)^2", "z^2", 0.9)),
        ("TRANS", "Enneper with g = sin(z)", "f = 1, g = sin(z)", ("1", "sin(z)", 1.5)),
        ("EXP", "Exponential", "f = 1, g = exp(z)", ("1", "exp(z)", 1.2)),
    ]

    class WEI_OT_free_preset(bpy.types.Operator):
        bl_idname = "wei.free_preset"
        bl_label = "Examples"
        bl_description = "Sets f(z) and g(z) from an example"
        bl_options = {'REGISTER', 'UNDO'}
        preset: EnumProperty(items=[(k, l, d) for k, l, d, _ in _FREE_PRESETS])

        def execute(self, context):
            pr = context.scene.wei_props
            for k, l, d, (f, g, r) in _FREE_PRESETS:
                if k == self.preset:
                    live = pr.live
                    pr.live = False
                    pr.expr_f, pr.expr_g, pr.radius = f, g, r
                    pr.live = live
                    _live(pr, context)
            return {'FINISHED'}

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

    # ---- traduzioni ------------------------------------------------------------------------
    # Il testo di base e' inglese; l'italiano e' qui sotto. Altre lingue: aggiungere un dizionario
    # analogo a _IT e inserirlo in _translations() con il codice della lingua (es. "fr_FR").
    _IT = {
        "Clip and thickness": "Ritaglio e spessore",
        "Sphere clip": "Ritaglio sferico",
        "Clip with a sphere": "Ritaglia con una sfera",
        "Cut the parts of the surface outside a sphere (useful for surfaces that extend to infinity)":
            "Taglia le parti di superficie fuori da una sfera (utile per le superfici che si estendono all'infinito)",
        "Clip radius": "Raggio ritaglio",
        "Radius of the clipping sphere, as a fraction of the half-size of the surface":
            "Raggio della sfera di ritaglio, come frazione della semidimensione della superficie",
        "Thickness": "Spessore",
        "Turns the surface into a shell with this thickness (a Solidify modifier, as a fraction of the object size); 0 = off":
            "Trasforma la superficie in un guscio con questo spessore (modificatore Solidify, in frazione della dimensione dell'oggetto); 0 = disattivato",
        "Sphere clip removed the whole surface; raise Clip radius":
            "Il ritaglio sferico ha eliminato tutta la superficie: aumentare il raggio di ritaglio",
        "Minimal surface to generate":
            "Superficie minima da generare",
        "Radius of the domain disk in the parameter plane (larger = a bigger portion of the surface)":
            "Raggio del disco di definizione nel piano del parametro (più grande = porzione di superficie più ampia)",
        "Half-range of the parameter ln r: how far the surface extends (catenoid, Henneberg)":
            "Semiampiezza del parametro ln r: quanto si estende la superficie (catenoide, Henneberg)",
        "Width of the Catalan strip along u, in multiples of π":
            "Larghezza della striscia di Catalan lungo u, in multipli di π",
        "Half-height of the Catalan strip along v":
            "Semialtezza della striscia di Catalan lungo v",
        "Number of mesh rows (radial, or along the first parameter)":
            "Numero di righe della mesh (in direzione radiale, o lungo il primo parametro)",
        "Number of mesh columns around the surface":
            "Numero di colonne della mesh attorno alla superficie",
        "Overall size of the generated surface, in Blender units":
            "Dimensione complessiva della superficie generata, in unità di Blender",
        "How the surface is colored":
            "Come viene colorata la superficie",
        "Color of side A, the side the normal points to":
            "Colore del lato A, quello verso cui punta la normale",
        "Color of side B, the opposite side":
            "Colore del lato B, quello opposto",
        "Regenerate the surface as soon as a parameter changes":
            "Rigenera la superficie appena si cambia un parametro",
        "Fraction of the fundamental domain covered by the patch (closer to 1 = larger piece)":
            "Frazione del dominio fondamentale coperta dal pezzo (più vicino a 1 = pezzo più grande)",
        "Messages and warnings from the last generation":
            "Messaggi e avvisi dell'ultima generazione",
        "Starting angle θ of the morph":
            "Angolo θ iniziale del morph",
        "Final angle θ of the morph":
            "Angolo θ finale del morph",
        "Number of shape keys (angles sampled between start and end)":
            "Numero di shape key (angoli campionati tra inizio e fine)",
        "Length of the animation on the timeline, in frames":
            "Durata dell'animazione sulla timeline, in fotogrammi",
        "Generates the selected surface as a new mesh object":
            "Genera la superficie selezionata come nuovo oggetto mesh",
        "Color from the Z coordinate":
            "Colore dalla coordinata Z",
        "No color mapping":
            "Nessuna mappatura di colore",
        "Scherk (patch)":
            "Scherk (pezzo)",
        "Enneper (k lobes)":
            "Enneper (k lobi)",
        "Enneper surface with k-fold lobe symmetry":
            "Superficie di Enneper con simmetria a k lobi",
        "Bour surface of order k (f = z^(k-1), g = z); k = 1 gives Enneper":
            "Superficie di Bour di ordine k (f = z^(k-1), g = z); k = 1 è Enneper",
        "Richmond surface (f = 1/z^2, g = z^k): one planar end":
            "Superficie di Richmond (f = 1/z^2, g = z^k): un'estremità planare",
        "Henneberg surface, non-orientable":
            "Superficie di Henneberg, non orientabile",
        "Catenoid - Helicoid":
            "Catenoide - Elicoide",
        "Catenoid (0°) deforming into the helicoid (90°)":
            "Catenoide (0°) che si deforma nell'elicoide (90°)",
        "Catalan surface, contains cycloids":
            "Superficie di Catalan, contiene cicloidi",
        "Surface with k catenoidal ends":
            "Superficie con k estremità catenoidali",
        "Doubly periodic Scherk surface (0°) and singly periodic one (90°)":
            "Scherk doppiamente periodica (0°) e singolarmente periodica (90°)",
        "Saddle Tower (Karcher)":
            "Torre a sella (Karcher)",
        "Karcher tower with 2k ends (0°) and its conjugate, a Jenkins-Serrin graph (90°)":
            "Torre di Karcher con 2k estremità (0°) e suo coniugato, grafico di Jenkins-Serrin (90°)",
        "Schwarz H (patch)":
            "Schwarz H (pezzo)",
        "Fundamental piece of Schwarz's H family":
            "Pezzo fondamentale della famiglia H di Schwarz",
        "Riemann's periodic surface: stacked planes joined by necks, parameter tau":
            "Superficie periodica di Riemann: piani impilati collegati da colli, parametro tau",
        "Costa surface: a torus with one planar end and two catenoidal ends":
            "Superficie di Costa: toro con un'estremità piana e due catenoidali",
        "Enneper with one handle: a torus with a single Enneper-type end":
            "Enneper con un manico: toro con una sola estremità di tipo Enneper",
        "Free Weierstrass":
            "Weierstrass libero",
        "Enter f(z) and g(z): surface X = Re( int f (1-g^2)/2, i f (1+g^2)/2, f g dz )":
            "Inserire f(z) e g(z): superficie X = Re( int f (1-g^2)/2, i f (1+g^2)/2, f g dz )",
        "Enneper - classic":
            "Enneper - classica",
        "Enneper - 2 lobes":
            "Enneper - 2 lobi",
        "Enneper - 3 lobes":
            "Enneper - 3 lobi",
        "Bour - order 2":
            "Bour - ordine 2",
        "Bour - order 3":
            "Bour - ordine 3",
        "Richmond - order 3":
            "Richmond - ordine 3",
        "Catenoid":
            "Catenoide",
        "Catenoid -> helicoid (45°)":
            "Catenoide -> elicoide (45°)",
        "Helicoid (2 turns)":
            "Elicoide (2 giri)",
        "Catalan - long":
            "Catalan - lungo",
        "Scherk - patch":
            "Scherk - pezzo",
        "Scherk - 3x3 checkerboard":
            "Scherk - scacchiera 3x3",
        "Scherk - tower (90°)":
            "Scherk - torre (90°)",
        "Saddle Tower - 4 wings":
            "Torre a sella - 4 ali",
        "Saddle Tower - 6 wings, 2 copies":
            "Torre a sella - 6 ali, 2 copie",
        "Saddle Tower - graph (90°)":
            "Torre a sella - grafico (90°)",
        "Riemann - tau 1 (self-conjugate)":
            "Riemann - tau 1 (autoconiugata)",
        "Costa - small holes":
            "Costa - fori piccoli",
        "Free - g = sin(z)":
            "Libero - g = sin(z)",
        "Free - g = exp(z)":
            "Libero - g = exp(z)",
        "Free - f = z, g = z^2":
            "Libero - f = z, g = z^2",
        "Enneper, 3 lobes":
            "Enneper a 3 lobi",
        "Enneper with g = sin(z)":
            "Enneper con g = sin(z)",
        "Exponential":
            "Esponenziale",
        "Rainbow (default)":
            "Arcobaleno (predefinita)",
        "Blue, cyan, yellow, red: the original scale":
            "Blu, ciano, giallo, rosso: la scala originale",
        "Logo (teal - orange)":
            "Logo (verde acqua - arancio)",
        "The logo colors: teal, cream, orange":
            "I colori dei loghi: verde acqua, crema, arancio",
        "Perceptually uniform, readable in grayscale too":
            "Percettivamente uniforme, leggibile anche in scala di grigi",
        "From black to purple, pink and cream":
            "Dal nero al viola, al rosa, al crema",
        "Blue - red":
            "Blu - rosso",
        "Diverging: blue, light gray, red":
            "Divergente: blu, grigio chiaro, rosso",
        "Ocean":
            "Oceano",
        "From deep blue to sea-foam white":
            "Dal blu profondo al bianco spuma",
        "Earth":
            "Terra",
        "From dark brown to light sand":
            "Dal bruno scuro alla sabbia chiara",
        "Grays":
            "Grigi",
        "Grayscale, useful as a base for materials":
            "Scala di grigi, utile come base per i materiali",
        "Surface":
            "Superficie",
        "Angle θ (°)":
            "Angolo θ (°)",
        "Associate family angle: 0 = base surface, 90 = conjugate":
            "Angolo della famiglia associata: 0 = superficie base, 90 = coniugata",
        "Number of lobes / ends":
            "Numero di lobi / estremità",
        "Domain radius":
            "Raggio dominio",
        "Half-height (ln r)":
            "Semialtezza (ln r)",
        "Turns":
            "Giri",
        "Turns of the helicoid":
            "Giri dell'elicoide",
        "Width u (×π)":
            "Larghezza u (×π)",
        "Half-height v":
            "Semialtezza v",
        "Radial resolution":
            "Risoluzione radiale",
        "Angular resolution":
            "Risoluzione angolare",
        "Size":
            "Dimensione",
        "Color":
            "Colore",
        "Gaussian curvature":
            "Curvatura gaussiana",
        "Color from |K| (log scale, invariant along the family)":
            "Colore dal modulo di K (scala log, invariante lungo la famiglia)",
        "Height (Z)":
            "Altezza (Z)",
        "Two sides (A/B)":
            "Due lati (A/B)",
        "One color for each side of the surface: A on the normal side, B on the opposite side":
            "Un colore per ciascun lato della superficie: A sul lato della normale, B sull'opposto",
        "None":
            "Nessuno",
        "Side A":
            "Lato A",
        "Side B":
            "Lato B",
        "Color scale used for curvature or height":
            "Scala di colori usata per la curvatura o l'altezza",
        "Invert":
            "Inverti",
        "Reverses the color scale":
            "Inverte la scala di colori",
        "Update in real time":
            "Aggiorna in tempo reale",
        "End spread":
            "Apertura estremità",
        "1 = equally spaced ends (regular Karcher tower); smaller values bring the ends together in pairs":
            "1 = estremità equidistanti (torre di Karcher regolare); valori minori avvicinano le estremità a coppie",
        "Disk radius":
            "Raggio disco",
        "Closer to 1 = longer wings and a more accurate edge":
            "Più vicino a 1 = ali più lunghe e bordo più preciso",
        "Reflected copies":
            "Copie per riflessione",
        "Bands added above and below (only at θ = 0°)":
            "Fasce aggiunte sopra e sotto (solo a θ = 0°)",
        "Parameter a":
            "Parametro a",
        "Schwarz H family (0 < a < 1; as a→1 it tends to the tower with k=3)":
            "Famiglia H di Schwarz (0 < a < 1; a→1 tende alla torre con k=3)",
        "Patch extent":
            "Estensione patch",
        "τ (lattice)":
            "τ (reticolo)",
        "Period ratio of the Riemann torus: changes the spacing and shape of the necks":
            "Rapporto dei periodi del toro di Riemann: cambia la distanza e la forma dei colli",
        "Holomorphic function f (variable z; allowed: + - * / ^ ( ), pi, e, i, sin, cos, exp, log, sqrt ...)":
            "Funzione olomorfa f (variabile z; ammessi + - * / ^ ( ), pi, e, i, sin, cos, exp, log, sqrt ...)",
        "Gauss map g (holomorphic or meromorphic)":
            "Mappa di Gauss g (olomorfa o meromorfa)",
        "Status":
            "Stato",
        "Repeats (tiling)":
            "Ripetizioni (tiling)",
        "Copies of the Scherk piece around the central one (only at θ = 0°)":
            "Copie del pezzo di Scherk attorno a quello centrale (solo a θ = 0°)",
        "Repeated periods":
            "Periodi ripetuti",
        "Periods added on each side along the translation (Riemann)":
            "Periodi aggiunti da ciascun lato lungo la traslazione (Riemann)",
        "End cut":
            "Taglio dell'estremità",
        "Radius of the hole around the ends (Costa, Costa-Hoffman-Meeks, Chen-Gackstatter)":
            "Raggio del foro attorno alle estremità (Costa, Costa-Hoffman-Meeks, Chen-Gackstatter)",
        "Costa-Hoffman-Meeks (genus k)":
            "Costa-Hoffman-Meeks (genere k)",
        "Costa surface generalised to genus k: one planar end and two catenoidal ends, k handles":
            "Superficie di Costa generalizzata al genere k: un'estremità piana e due catenoidali, k manici",
        "Costa-Hoffman-Meeks - genus 2":
            "Costa-Hoffman-Meeks - genere 2",
        "Costa-Hoffman-Meeks - genus 3":
            "Costa-Hoffman-Meeks - genere 3",
        "Costa-Hoffman-Meeks - genus 5":
            "Costa-Hoffman-Meeks - genere 5",
        "Genus":
            "Genere",
        "Genus k of the Costa-Hoffman-Meeks surface (number of handles); 1 is the Costa surface":
            "Genere k della superficie di Costa-Hoffman-Meeks (numero di manici); 1 è la superficie di Costa",
        "From (°)":
            "Da (°)",
        "To (°)":
            "A (°)",
        "Steps":
            "Passi",
        "Frames":
            "Fotogrammi",
        "Generate":
            "Genera",
        "Create morph animation":
            "Crea animazione morph",
        "Creates shape keys along the associate family and animates them on the timeline":
            "Crea shape key lungo la famiglia associata e le anima sulla timeline",
        "Export parameters":
            "Esporta parametri",
        "Saves the current parameters to a JSON file":
            "Salva i parametri correnti in un file JSON",
        "Import parameters":
            "Importa parametri",
        "Loads the parameters from a JSON file and generates the surface":
            "Carica i parametri da un file JSON e genera la superficie",
        "Preset gallery":
            "Galleria preset",
        "Sets the parameters of a known surface and generates it":
            "Imposta i parametri di una superficie nota e la genera",
        "Examples":
            "Esempi",
        "Sets f(z) and g(z) from an example":
            "Imposta f(z) e g(z) con un esempio",
        "Domain":
            "Dominio",
        "Associate family":
            "Famiglia associata",
        "Mesh and color":
            "Mesh e colore",
        "Morph animation":
            "Animazione morph",
        "Parameters (JSON file)":
            "Parametri (file JSON)",
        "Export":
            "Esporta",
        "Import":
            "Importa",
        "A: normal side; B: opposite side":
            "A: lato della normale; B: lato opposto",
        "Henneberg is non-orientable: A and B":
            "Henneberg è non orientabile: A e B si",
        "swap along the edge of the drawing.":
            "scambiano lungo il bordo del disegno.",
        "warning: f or g cannot be evaluated over the whole disk":
            "attenzione: f o g non valutabili in tutto il disco",
        "warning: f or g not finite at some points of the disk (pole or branch): reducing the radius makes the surface more reliable":
            "attenzione: f o g non finite in alcuni punti del disco (polo o ramo): riducendo il raggio la superficie è più affidabile",
        "warning: possible pole of g or f in the disk: the mesh may be distorted, try reducing the radius":
            "attenzione: possibile polo di g o di f nel disco: la mesh può risultare deformata, provare a ridurre il raggio",
        "empty expression":
            "espressione vuota",
        "invalid syntax: %s":
            "sintassi non valida: %s",
        "element not allowed in: %s":
            "elemento non ammesso in: %s",
        "unknown name '%s' (use z, pi, e, i, sin, cos, ...)":
            "nome sconosciuto '%s' (usare z, pi, e, i, sin, cos, ...)",
        "constant not allowed in: %s":
            "costante non ammessa in: %s",
        "call not allowed in: %s":
            "chiamata non ammessa in: %s",
        "calculation error: %s":
            "errore nel calcolo: %s",
        "f or g not finite in the disk |z| < %.3g (singularity or invalid branch)":
            "f o g non finite nel disco |z| < %.3g (singolarità o ramo non valido)",
        "No surface to animate: press Generate first.":
            "Nessuna superficie da animare: premere prima Genera.",
        "Morph created: %d steps over %d frames":
            "Morph creato: %d passi su %d fotogrammi",
        "unrecognized file (different format)":
            "file non riconosciuto (formato diverso)",
        "the file belongs to another add-on (%s)":
            "il file appartiene a un altro plug-in (%s)",
        "file has no parameters":
            "file privo dei parametri",
        "%s: invalid value (%r)":
            "%s: valore non valido (%r)",
        "Write failed: %s":
            "Scrittura non riuscita: %s",
        "Parameters saved: %s":
            "Parametri salvati: %s",
        "Import failed: %s":
            "Importazione non riuscita: %s",
        "Imported %d parameters":
            "Importati %d parametri",
    }

    def _translations():
        d = {}
        for en, it in _IT.items():
            d[("*", en)] = it
            d[("Operator", en)] = it
        return {"it_IT": d}

    _classes = (WEI_Props, WEI_OT_generate, WEI_OT_bake_morph, WEI_OT_apply_preset, WEI_OT_free_preset,
                WEI_OT_export_params, WEI_OT_import_params, WEI_PT_panel)

    def register():
        try:
            bpy.app.translations.unregister(__name__)
        except (ValueError, KeyError):
            pass
        bpy.app.translations.register(__name__, _translations())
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

    if __name__ == "__main__":
        register()
