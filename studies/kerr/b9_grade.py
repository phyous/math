"""Bound formal large-spin degree in the original data using a restricted parser.

Takes a local copy of the authors' 28 December v3 angular flux text as argv[1].
Only parses an additive algebraic syntax. Never executes downloaded expressions.
"""

import ast
import hashlib
import re
import sys
from collections import defaultdict
from pathlib import Path

SHA = "09caea9ed70605cc466ae808154a6efb9e7c1a082cd2ed5a2d819c94115e34c7"


def split_outer(text, delimiters):
    depth = start = 0
    for i, c in enumerate(text):
        if c in "([{":
            depth += 1
        elif c in ")]}":
            depth -= 1
        elif depth == 0 and c in delimiters:
            yield text[start:i].strip()
            start = i + 1
    yield text[start:].strip()


def grade(t):
    if isinstance(t, ast.Constant) and type(t.value) is int:
        return 0
    if isinstance(t, ast.Name):
        if t.id in {"a", "kap", "kapM1"}:
            return 1
        if t.id in {"e", "Pi", "EulerGamma", "v", "p", "LogKap"}:
            return 0
        raise ValueError(t.id)
    if isinstance(t, ast.UnaryOp) and isinstance(t.op, (ast.USub, ast.UAdd)):
        return grade(t.operand)
    if isinstance(t, ast.Subscript) and isinstance(t.value, ast.Name):
        if t.value.id in {"RePsi", "ImPsi", "RePsiT"}:
            r, sigma, arg = t.slice.elts
            assert sigma.value in (1, 2, 3) and r.value in (0, 1, 2) and arg.id == "a"
            return 2 * (1 + r.value)
        if t.value.id in {"Log", "Zeta"}:
            assert grade(t.slice) == 0
            return 0
    if isinstance(t, ast.BinOp):
        if isinstance(t.op, (ast.Add, ast.Sub)):
            return max(grade(t.left), grade(t.right))
        if isinstance(t.op, ast.Mult):
            return grade(t.left) + grade(t.right)
        if isinstance(t.op, ast.Div):
            assert re.fullmatch(r"[0-9* ()kap]+", ast.unparse(t.right))
            return grade(t.left) - grade(t.right)
        if isinstance(t.op, ast.Pow):
            assert isinstance(t.right, ast.Constant) and t.right.value >= 0
            return grade(t.left) * t.right.value
    raise ValueError(ast.dump(t))


def main(path):
    data = Path(path).read_bytes()
    assert hashlib.sha256(data).hexdigest() == SHA
    raw = data.decode().split("SeriesData[v, 0, {")[1].rsplit("}", 1)[0]
    orders = list(split_outer(raw, ","))
    assert len(orders) == 21
    counts = defaultdict(int)
    for term in split_outer(orders[19], "+-"):
        if not term:
            continue
        if "Psi" in term:
            kind = "polygamma"
        elif "Log[kap]" in term:
            kind = "log(kappa)"
        elif "kap" in term:
            kind = "kappa"
        else:
            kind = "explicit"
        expr = term.replace("^", "**").replace("Log[kap]", "LogKap")
        d = grade(ast.parse(expr, mode="eval").body)
        counts[kind, d] += 1
        if d >= 9:
            assert d == 9 and kind == "explicit" and "a^9" in term
    for name in ("explicit", "kappa", "log(kappa)", "polygamma"):
        subtotal = sum(c for (t, d), c in counts.items() if t == name)
        max_d = max(d for (t, d) in counts if t == name)
        print(name, "terms", subtotal, "max grade", max_d)
    assert counts["explicit", 9] == 10


if __name__ == "__main__":
    main(sys.argv[1])
