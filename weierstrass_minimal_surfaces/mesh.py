# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Costantino Vita ("Drakan")
"""Mesh helpers: colour palettes and vertex colours, welding, stacking of copies, exact clipping against a sphere."""

import math
import numpy as np


def hex_lin(hexes):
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
    return (pid, label, desc, np.linspace(0.0, 1.0, n) if ts is None else np.array(ts, float), hex_lin(hexes))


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


def flat(A, pole):
    if pole:
        return np.concatenate([A[0, 0][None], A[1:].reshape((-1,) + A.shape[2:])])
    return A.reshape((-1,) + A.shape[2:])


def weld_last_row(verts, faces, rgba, nr, C):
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


def clip_geo(geo, frac, plan=None):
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
