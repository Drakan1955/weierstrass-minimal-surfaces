# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Costantino Vita ("Drakan")
"""Restricted evaluation of the free expressions f(z), g(z): a whitelisted AST evaluator that never runs arbitrary code."""

import ast
import math
import operator
import numpy as np
from .i18n import tr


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
_BINOPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
          ast.Div: operator.truediv, ast.Pow: operator.pow}


def free_warning(fz, gz, radius):
    """Avviso (stringa) se nel disco |z| < radius ci sono poli o valori non finiti fuori dai raggi
    di integrazione; None se tutto sembra regolare. Campiona il disco su una griglia polare."""
    r = radius * (np.arange(1, 81) / 80.0)
    a = (np.arange(240) + 0.37) * math.tau / 240.0
    z = r[:, None] * np.exp(1j * a)[None, :]
    try:
        with np.errstate(all="ignore"):
            f, g = fz(z), gz(z)
            h = np.abs(f) * (1.0 + np.abs(g) ** 2)
    except (ValueError, ArithmeticError, TypeError):
        return tr("warning: f or g cannot be evaluated over the whole disk")
    if not np.isfinite(h).all():
        return tr("warning: f or g not finite at some points of the disk (pole or branch): reducing the radius makes the surface more reliable")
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
            return tr("warning: possible pole of g or f in the disk: the mesh may be distorted, try reducing the radius")
        z0, hmax, step = zz[j], float(hh[j]), step / 10.0
    return None


def compile_expr(text):
    """Compiles an expression in the (complex) variable z into a function z -> value.
    Allowed: + - * / ** ^, parentheses, pi, e, i, and the functions sin cos tan sinh cosh tanh exp log
    sqrt asin acos atan ... The text is parsed to an AST, checked against a whitelist and turned into
    a tree of closures: the text is never run as Python code."""
    text = (text or "").strip().replace("^", "**")
    if not text:
        raise ValueError(tr("empty expression"))
    fn = _EXPR_CACHE.get(text)
    if fn is not None:
        return fn
    try:
        tree = ast.parse(text, mode="eval")
    except SyntaxError:
        raise ValueError(tr("invalid syntax: %s") % text)
    for node in ast.walk(tree):
        if not isinstance(node, _EXPR_OK):
            raise ValueError(tr("element not allowed in: %s") % text)
        if isinstance(node, ast.Name) and node.id not in _EXPR_FUNCS and node.id not in _EXPR_CONSTS \
                and node.id != "z":
            raise ValueError(tr("unknown name '%s' (use z, pi, e, i, sin, cos, ...)") % node.id)
        if isinstance(node, ast.Constant) and not isinstance(node.value, (int, float, complex)):
            raise ValueError(tr("constant not allowed in: %s") % text)
        if isinstance(node, ast.Call) and (not isinstance(node.func, ast.Name)
                                           or node.func.id not in _EXPR_FUNCS or node.keywords):
            raise ValueError(tr("call not allowed in: %s") % text)
    evaluate = _closure(tree.body)

    def fn(z):
        with np.errstate(all="ignore"):
            return evaluate(z) + 0.0 * z
    if len(_EXPR_CACHE) > 64:
        _EXPR_CACHE.clear()
    _EXPR_CACHE[text] = fn
    return fn


def _closure(node):
    """Turns a validated AST node into a function z -> value."""
    if isinstance(node, ast.Constant):
        v = float(node.value) if type(node.value) is int else node.value   # no huge ints: 9**9**9 overflows at once
        return lambda z: v
    if isinstance(node, ast.Name):
        if node.id == "z":
            return lambda z: z
        v = _EXPR_CONSTS[node.id]
        return lambda z: v
    if isinstance(node, ast.UnaryOp):
        a = _closure(node.operand)
        if isinstance(node.op, ast.USub):
            return lambda z: -a(z)
        return lambda z: +a(z)
    if isinstance(node, ast.BinOp):
        a, b = _closure(node.left), _closure(node.right)
        op = _BINOPS[type(node.op)]
        return lambda z: op(a(z), b(z))
    if isinstance(node, ast.Call):
        f = _EXPR_FUNCS[node.func.id]
        args = [_closure(x) for x in node.args]
        return lambda z: f(*[x(z) for x in args])
    raise ValueError("unsupported node")   # not reachable: the tree has been validated
