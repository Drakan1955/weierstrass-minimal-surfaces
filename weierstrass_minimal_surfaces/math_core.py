# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Costantino Vita ("Drakan")
"""Mathematics: Weierstrass data (holomorphic maps) of the surfaces, theta/elliptic functions of the lattices, associate family, normalisation, Gaussian curvature."""

import math
import numpy as np


def phi_enneper(w, k):
    n = 2 * k + 1
    p1 = 0.5 * (w - w ** n / n)
    p2 = 0.5j * (w + w ** n / n)
    p3 = w ** (k + 1) / (k + 1)
    return p1, p2, p3


def phi_catenoid(lw):
    z = np.exp(lw)
    return 0.5 * (-1.0 / z - z), 0.5j * (-1.0 / z + z), lw


def phi_henneberg(z):
    p1 = 0.5 * (z - z ** 3 / 3.0 + z ** -3 / 3.0 - 1.0 / z)
    p2 = 0.5j * (z + z ** 3 / 3.0 + z ** -3 / 3.0 + 1.0 / z)
    p3 = 0.5 * (z ** 2 + z ** -2)
    return p1, p2, p3


def phi_scherk(z):
    return (2.0 * np.arctan(z),
            1j * np.log((1.0 + z) / (1.0 - z)),
            np.log((1.0 + z * z) / (1.0 - z * z)))


def phi_catalan(w):
    return w - np.sin(w), 1.0 - np.cos(w), 4j * np.cos(w / 2.0)


def _dphi_jorge_meeks(zeta, k):
    g = zeta ** (k - 1)
    f = 1.0 / (zeta ** k - 1.0) ** 2
    return 0.5 * f * (1.0 - g * g), 0.5j * f * (1.0 + g * g), f * g


_GL_X, _GL_W = np.polynomial.legendre.leggauss(24)


def phi_radial(w, dphi):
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


def phi_jorge_meeks(w, k):
    return phi_radial(w, lambda z: _dphi_jorge_meeks(z, k))


def dphi_saddle(zeta, n, c):
    """Torre di Karcher: g = z^(n-1), f = 1/(z^2n - 2 c z^n + 1), c = cos(n*theta_end)."""
    g = zeta ** (n - 1)
    f = 1.0 / (zeta ** (2 * n) - 2.0 * c * zeta ** n + 1.0)
    return 0.5 * f * (1.0 - g * g), 0.5j * f * (1.0 + g * g), f * g


def dphi_schwarz_h(s, a):
    """Schwarz H nel piano s (z = s^2): g = z, eta = dz/w, w^2 = z (z^3+a^3)(z^3+a^-3)
    => eta = 2 ds / sqrt((s^6+a^3)(s^6+a^-3)); Phi' = ((1-g^2), i(1+g^2), 2g) * eta."""
    g = s * s
    eta = 2.0 / (np.sqrt(s ** 6 + a ** 3) * np.sqrt(s ** 6 + a ** -3))
    return (1.0 - g * g) * eta, 1j * (1.0 + g * g) * eta, 2.0 * g * eta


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


def wp_sq(z):
    th, d1, d2, _ = _theta_all(z)
    a, b = d1 / th, d2 / th
    return -math.pi - math.pi ** 2 * (b - a * a)


def wpp_sq(z):
    th, d1, d2, d3 = _theta_all(z)
    a, b, c = d1 / th, d2 / th, d3 / th
    return -math.pi ** 3 * ((c - a * b) - 2.0 * a * (b - a * a))


WP_E1 = float(wp_sq(0.5).real)          # e1 = wp(1/2) = 6.8751858...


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


def phi_riemann(u, tau):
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


def phi_chen_gackstatter(z):
    e1 = WP_E1
    g2 = 4.0 * e1 * e1
    c = math.sqrt(3.0 * math.pi / (2.0 * g2))
    zt, wp, wpp = _zeta_sq(z), wp_sq(z), wpp_sq(z)
    k = 2.0 * math.pi / g2
    p1 = -2.0 * zt - k * wpp + 2.0 * math.pi * z
    p2 = 1j * (-2.0 * zt + k * wpp - 2.0 * math.pi * z)
    p3 = 4.0 * c * wp
    return p1, p2, p3


def phi_costa(z):
    """Dati di Costa: g = A/wp', f dz = wp dz, A^2 = 8 pi e1^2 (periodi reali nulli)."""
    e1 = WP_E1
    A = math.sqrt(8.0 * math.pi) * e1
    k = A * A / (32.0 * e1 ** 3)
    zt = _zeta_sq(z)
    S = _zeta_sq(z + 0.5) - _zeta_sq(z + 0.5j) + 2.0 * e1 * z
    p1 = -0.5 * zt + k * S
    p2 = -0.5j * zt - 1j * k * S
    wp = wp_sq(z)
    ratio = (wp - e1) / (wp + e1)
    ang = np.unwrap(np.unwrap(np.angle(ratio), axis=1), axis=0) if ratio.ndim == 2 else np.angle(ratio)
    L = np.log(np.abs(ratio)) + 1j * ang
    p3 = (A / (8.0 * e1)) * L
    return p1, p2, p3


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
