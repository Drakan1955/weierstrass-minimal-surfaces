# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Costantino Vita ("Drakan")
"""Catalogue of the surfaces and of the ready-made presets (data only)."""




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


SURF_DESC = {i: d for i, l, d in SURFACES}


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


PRESET_RESET = ("angle", "k", "genus", "radius", "h", "turns", "width_u", "half_v", "spread", "rho", "copies",
                 "a_h", "hfrac", "tau", "periods", "tiles", "end_cut", "expr_f", "expr_g")


FREE_PRESETS = [
    ("ENNEPER", "Enneper", "f = 1, g = z", ("1", "z", 1.2)),
    ("ENNEPER3", "Enneper, 3 lobes", "f = 1, g = z^2", ("1", "z^2", 1.0)),
    ("BOUR", "Bour", "f = z, g = z", ("z", "z", 1.2)),
    ("SCHERK", "Scherk (patch)", "f = 4/(1-z^4), g = z", ("4/(1-z^4)", "z", 0.98)),
    ("JM3", "Jorge-Meeks 3-noid", "f = 1/(z^3-1)^2, g = z^2", ("1/(z^3-1)^2", "z^2", 0.9)),
    ("TRANS", "Enneper with g = sin(z)", "f = 1, g = sin(z)", ("1", "sin(z)", 1.5)),
    ("EXP", "Exponential", "f = 1, g = exp(z)", ("1", "exp(z)", 1.2)),
]
