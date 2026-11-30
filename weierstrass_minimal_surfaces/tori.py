# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Costantino Vita ("Drakan")
"""Mesh builders of the surfaces with handles: polar cells for Costa, Chen-Gackstatter, Riemann and the Costa-Hoffman-Meeks tiles."""

import math
import numpy as np
from .math_core import WP_E1, associate, gauss_curvature, normalization, phi_costa, phi_riemann, wp_sq, wpp_sq
from .mesh import color_scalar, flat, scalar_to_rgba, topology


def torus_z(p):
    """Quadrato fondamentale [-1/2,1/2]^2 in coordinate polari attorno al punto 0:
    righe dal raggio end_cut fino al bordo, colonne sfasate di mezzo passo."""
    nr, nc = int(p["nr"]), int(p["nc"])
    nc = max(8, -(-nc // 8) * 8)            # multiplo di 8: gli angoli del quadrato sono vertici
    phi = np.arange(nc + 1) * math.tau / nc
    rsq = 0.5 / np.maximum(np.abs(np.cos(phi)), np.abs(np.sin(phi)))
    rmin = min(max(p["end_cut"], 0.02), 0.45)
    t = (np.linspace(0.0, 1.0, nr) ** 1.5)[:, None]
    r = rmin + (rsq[None, :] - rmin) * t
    return r * np.exp(1j * phi)[None, :]


_CELL_CACHE = {}


def _quad_angles(nc, hx, hy):
    m = max(2, nc // 4)
    alpha = math.atan2(hy, hx)
    n1 = min(m - 1, max(1, int(round(m * alpha / (0.5 * math.pi)))))
    q1 = np.linspace(0.0, alpha, n1, endpoint=False)
    q2 = np.linspace(alpha, 0.5 * math.pi, m - n1, endpoint=False)
    B = np.concatenate([q1, q2, [0.5 * math.pi]])
    return np.concatenate([B[:-1], math.pi - B[::-1][:-1], math.pi + B[:-1],
                           math.tau - B[::-1][:-1], [math.tau]])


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


def build_cells(p, theta_deg, colors, weld, spec):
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
                sh = [round((seen[kz] - v) / (math.tau * step)) for kz, v in zip(keyof(zo), im) if kz in seen]
                if sh:
                    cell["Phi"][..., 2] += 1j * int(np.median(sh)) * math.tau * step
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
        verts.append(flat(X[:, :-1], pole))
        if colors and p["color_mode"] != "NONE":
            K = gauss_curvature(X0, True, pole)
            sc = color_scalar(p["color_mode"], K, X0)
            rgbas.append(flat(sc[:, :-1], pole) if sc is not None else None)
        zkeys.append(flat(cell["z"][:, :-1], pole))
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


def costa_spec(p):
    e = min(0.67 * max(p["end_cut"], 0.03), 0.24)
    A = math.sqrt(8.0 * math.pi) * WP_E1
    return dict(tag="costa", phi_fn=lambda z: np.stack(phi_costa(z), -1),
                centers=(0.0 + 0.0j, 0.5 + 0.0j, 0.0 + 0.5j, 0.5 + 0.5j),
                radii=(e, 0.25 * e, 0.25 * e, 0.0), hx=0.25, hy=0.25, base=(0, 1, 2, 3),
                mod=(1.0, 1.0), branch_fix=True, branch_step=A / (8.0 * WP_E1))


def riemann_spec(p):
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
    return dict(tag="riemann%.6f" % tau, phi_fn=lambda z: np.stack(phi_riemann(z, tau), -1),
                centers=centers, radii=radii, hx=hx, hy=hy, base=(0, 1, 2, 3),
                mod=(None, tau), branch_fix=False)


def _build_costa(p, theta_deg, colors=True, weld_periodic=False):
    return build_cells(p, theta_deg, colors, weld_periodic, costa_spec(p))


_H0 = 1.0 if float(wp_sq(0.25 + 0.25j).imag) > 0 else -1.0     # semipiano immagine della tessera base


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
        th = np.linspace(0.0, math.tau, N, endpoint=False)
        z = 0.5 + 0.8 * np.exp(1j * th)
        dz = 0.8j * np.exp(1j * th)
        f = z ** k * (z * z - 1.0)
        ang = np.unwrap(np.angle(f))
        ang = ang - ang[0]
        w = np.abs(f) ** (1.0 / (k + 1)) * np.exp(1j * ang / (k + 1))
        A = np.sum(w * dz / (z * z - 1.0)) * math.tau / N
        B = np.sum(dz / (w * (z * z - 1.0))) * math.tau / N
        v = float((-A / B).real)
        _CHM_C2[k] = v
    return v


def _chm_neighbor(tile, edge, k):
    hs, j = tile
    jn = j if edge in ("A", "C") else j + int(hs)        # lati B, D: T+_j ~ T-_(j+1)
    return (-hs, jn % (k + 1))


def _chm_z(u, hs):
    """z = wp(u)/e1 sulla tessera con semipiano hs (coniugato se hs non e' il semipiano base)."""
    z = wp_sq(u) / WP_E1
    return np.where(hs != _H0, np.conj(z), z)


def _chm_zloc(d, hs):
    """z vicino al punto regolare, d = u - u0: z = -e1 d^2 (coniugato sulle tessere speculari)."""
    z = -WP_E1 * d * d
    return np.where(hs != _H0, np.conj(z), z)


def _chm_zdz(u, v, hs, up=None):
    """z e dz/ds lungo un cammino con du/ds = v. Se up e' il punto regolare (z = 0), vicino a
    esso si usa z = -e1 d^2 (errore relativo ~d^4): il calcolo numerico di wp perde precisione."""
    z = wp_sq(u) / WP_E1
    dz = wpp_sq(u) / WP_E1 * v
    if up is not None:
        d = u - up
        near = np.abs(d) < 0.01
        z = np.where(near, -WP_E1 * d * d, z)
        dz = np.where(near, -2.0 * WP_E1 * d * v, dz)
    cj = hs != _H0
    return np.where(cj, np.conj(z), z), np.where(cj, np.conj(dz), dz)


def _chm_w(z, hs, jj, k):
    """Ramo di w sulla tessera: argomenti in (0,pi) per hs = +1, (-pi,0) per hs = -1; foglio jj."""
    im = np.copysign(np.abs(z.imag), hs)
    zr = z.real
    a0, a1, a2 = np.arctan2(im, zr), np.arctan2(im, zr - 1.0), np.arctan2(im, zr + 1.0)
    zf = zr + 1j * im
    mag = np.abs(zf) ** (k / (k + 1.0)) * (np.abs(zf - 1.0) * np.abs(zf + 1.0)) ** (1.0 / (k + 1.0))
    return mag * np.exp(1j * ((k * a0 + a1 + a2) / (k + 1.0) + math.tau * jj / (k + 1.0)))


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


def build_chm(p, theta_deg, colors=True, weld=True):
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
        v = flat(X[:, :-1], pole)
        verts.append(v)
        if colors and p["color_mode"] != "NONE":
            sc = color_scalar(p["color_mode"], gauss_curvature(X0, True, pole), X0)
            rgbas.append(flat(sc[:, :-1], pole) if sc is not None else None)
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
