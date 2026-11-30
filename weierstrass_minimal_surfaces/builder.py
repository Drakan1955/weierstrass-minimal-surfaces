# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Costantino Vita ("Drakan")
"""Geometry entry point: the domain of each surface and build(), which turns parameters and angle into vertices, faces and colours."""

import math
import numpy as np
from .expr import compile_expr, free_warning
from .i18n import tr
from .math_core import (associate, dphi_saddle, dphi_schwarz_h, gauss_curvature,
    normalization, phi_catalan, phi_catenoid, phi_chen_gackstatter,
    phi_enneper, phi_henneberg, phi_jorge_meeks, phi_radial,
    phi_scherk)
from .mesh import (clip_geo, color_scalar, flat, scalar_to_rgba,
    stack_reflections, stack_translations, topology, weld_last_row)
from .tori import build_cells, build_chm, costa_spec, riemann_spec, torus_z


def domain_phi(p):
    """Griglia (nr, nc+1) del dominio e Phi corrispondente.
    Restituisce dict(Phi, pole, always, at0):
      pole   = la prima riga e' un punto unico (centro del disco)
      always = l'anello si chiude per ogni theta
      at0    = l'anello si chiude per theta = 0 (e pi)"""
    s = p["surface"]
    nr, nc = int(p["nr"]), int(p["nc"])
    t = np.linspace(0.0, 1.0, nr)
    ph = np.linspace(0.0, math.tau, nc + 1)
    E = np.exp(1j * ph)[None, :]
    if s == "ENNEPER":
        w = (p["radius"] * t)[:, None] * E
        Phi = phi_enneper(w, int(p["k"]))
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
    if s == "RIEMANN":      # costruita da build_cells
        return dict(Phi=np.zeros((2, 2, 3)), pole=False, always=True, at0=True)
    if s == "FREE":
        fz = compile_expr(p["expr_f"])
        gz = compile_expr(p["expr_g"])
        w = (p["radius"] * t)[:, None] * E

        def dphi(zeta):
            f, g = fz(zeta), gz(zeta)
            return 0.5 * f * (1.0 - g * g), 0.5j * f * (1.0 + g * g), f * g
        try:
            Phi = np.stack(phi_radial(w, dphi), -1)
        except (ValueError, ArithmeticError, TypeError) as e:
            raise ValueError(tr("calculation error: %s") % e)
        if not np.isfinite(Phi).all():
            raise ValueError(tr("f or g not finite in the disk |z| < %.3g (singularity or invalid branch)")
                             % p["radius"])
        return dict(Phi=Phi, pole=True, always=True, at0=True,
                    warn=free_warning(fz, gz, p["radius"]))
    if s == "JORGE_MEEKS":
        w = (min(p["radius"], 0.97) * t)[:, None] * E
        Phi = phi_jorge_meeks(w, int(p["k"]))
        return dict(Phi=np.stack(Phi, -1), pole=True, always=True, at0=True)
    if s == "SADDLE":
        n = max(2, int(p["k"]))
        c = math.cos(p["spread"] * 0.5 * math.pi)
        R = min(p["rho"], 0.9995)
        r = R * np.sin(0.5 * math.pi * t)
        # colonne sfasate di mezzo passo: nessuna cade su un polo
        ph2 = (np.arange(nc + 1) + 0.5) * math.tau / nc
        w = r[:, None] * np.exp(1j * ph2)[None, :]
        Phi = phi_radial(w, lambda z: dphi_saddle(z, n, c))
        return dict(Phi=np.stack(Phi, -1), pole=True, always=True, at0=True)
    if s == "SCHWARZ_H":
        a = p["a_h"]
        rho = p["hfrac"] * math.sqrt(a)
        w = (rho * t)[:, None] * E
        Phi = phi_radial(w, lambda z: dphi_schwarz_h(z, a))
        return dict(Phi=np.stack(Phi, -1), pole=True, always=True, at0=True)
    if s == "CHEN_GACK":
        z = torus_z(p)
        return dict(Phi=np.stack(phi_chen_gackstatter(z), -1), pole=False, always=True, at0=True)
    if s in ("COSTA", "COSTA_HM"):      # la geometria di Costa e' costruita da _build_costa (4 celle)
        return dict(Phi=np.zeros((2, 2, 3)), pole=False, always=True, at0=True)
    if s == "SCHERK":
        r = min(p["radius"], 0.999) * np.sin(0.5 * math.pi * t)
        w = r[:, None] * E
        return dict(Phi=np.stack(phi_scherk(w), -1), pole=True, always=True, at0=True)
    if s == "CATENOID":
        rho = np.linspace(-p["h"], p["h"], nr)
        phi = np.linspace(0.0, math.tau * p["turns"], nc + 1)
        lw = rho[:, None] + 1j * phi[None, :]
        return dict(Phi=np.stack(phi_catenoid(lw), -1), pole=False,
                    always=False, at0=abs(p["turns"] - 1.0) < 1e-9)
    if s == "HENNEBERG":
        rho = np.linspace(-p["h"], p["h"], nr)
        z = np.exp(rho[:, None] + 1j * ph[None, :])
        return dict(Phi=np.stack(phi_henneberg(z), -1), pole=False, always=True, at0=True)
    if s == "CATALAN":
        u = np.linspace(-p["width_u"] * math.pi, p["width_u"] * math.pi, nr)
        v = np.linspace(-p["half_v"], p["half_v"], nc + 1)
        w = u[:, None] + 1j * v[None, :]
        return dict(Phi=np.stack(phi_catalan(w), -1), pole=False, always=False, at0=False)
    raise ValueError(s)


def build(p, theta_deg, wrap=None, colors=True, copies=None, keep=None):
    """Geometria completa, con ritaglio sferico opzionale. Restituisce dict(verts, faces, rgba, wrap, topo)."""
    geo = _build_inner(p, theta_deg, wrap, colors, copies)
    if p.get("clip"):
        geo, mask = clip_geo(geo, p.get("clip_radius", 0.8), keep)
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
        return build_chm(p, theta_deg, colors, weld)
    if p["surface"] in ("COSTA", "RIEMANN"):
        # wrap non None => chiamata dal bake: topologia costante, nessuna saldatura periodica
        weld = wrap is None and abs(math.sin(math.radians(theta_deg))) < 1e-9
        spec = costa_spec(p) if p["surface"] == "COSTA" else riemann_spec(p)
        return build_cells(p, theta_deg, colors, weld, spec)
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
    verts = flat(Xu, pole)
    rgba = None
    if colors and p["color_mode"] != "NONE":
        X0 = (Phi.real - center) * scale
        K = gauss_curvature(X0, dom["at0"], pole)
        s = color_scalar(p["color_mode"], K, X0)
        if s is not None:
            sc = s[:, :-1] if wrap else s
            rgba = scalar_to_rgba(flat(sc, pole), p.get("palette", "RAINBOW"), p.get("palette_rev", False))
    faces = topology(nr, Xu.shape[1], pole, wrap)
    verts = verts.astype(np.float32)
    if dom.get("hole") is not None:
        hk = flat(dom["hole"][:, :-1] if wrap else dom["hole"], pole)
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
        verts, faces, rgba = weld_last_row(verts, faces, rgba, nr, Xu.shape[1])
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
