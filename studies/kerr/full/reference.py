"""Compile the UNC v3 data with a restricted arithmetic parser."""

from fractions import Fraction as Q
from collections import defaultdict
from functools import lru_cache
import ast, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import b9_grade as bg
import hashlib

sys.setrecursionlimit(30000)


# Exact sparse polynomials in e, a, kap, and a test seed.
def term(x=1, e=0, a=0, k=0, s=0):
    return {(e, a, k, s): Q(x)} if x else {}


def add(x, y, sign=1):
    for k, v in y.items():
        x[k] = x.get(k, 0) + sign * v
        if not x[k]:
            del x[k]
    return x


def mul(x, y):
    z = defaultdict(Q)
    for (e1, a1, k1, s1), u in x.items():
        for (e, a, k, s), v in y.items():
            if e + e1 <= 20:
                z[e + e1, a + a1, k + k1, s + s1] += u * v
    return {k: v for k, v in z.items() if v}


def power(x, n):
    if n < 0:
        assert len(x) == 1
        (((e, a, k, s), v),) = x.items()
        assert e == a == s == 0
        return term(v**n, k=k * n)
    y = term()
    for _ in range(n):
        y = mul(y, x)
    return y


def binom(x, b, log=False):
    y = term()
    z = {} if log else term()
    for j in range(1, 11):
        y = mul(y, x)
        mult = Q((-1) ** (j - 1), j) if log else b
        z = add(z, mul(y, term(mult)))
        if not log:
            b *= Q(1, 2) - j
            b /= j + 1
    return z


root = binom(term(-1, e=2), Q(1, 2))
lookup = dict(
    SqrtE=root,
    LogE=binom(term(-1, e=2), 0, True),
    LogH=binom(mul(add(root.copy(), term(-1)), term(Q(1, 2))), 0, True),
    a=term(a=1),
    e=term(e=1),
    kap=term(k=1),
    kapM1=add(term(k=1), term(-1)),
    EulerGamma={},
    Pi={},
)


def read(t):
    if isinstance(t, ast.Constant) and type(t.value) == int:
        return term(t.value)
    if isinstance(t, ast.Name):
        if probe >= 3 and t.id in ("EulerGamma", "Pi"):
            return term(17 if t.id == "EulerGamma" else (0 if probe >= 9 else 13))
        return lookup[t.id].copy()
    if isinstance(t, ast.UnaryOp):
        assert isinstance(t.op, ast.USub)
        return mul(term(-1), read(t.operand))
    if isinstance(t, ast.Subscript):
        name = t.value.id
        if probe >= 3 and name == "Log":
            if isinstance(t.slice, ast.Name):
                assert t.slice.id in ("p", "kap")
                return term(23 if t.slice.id == "kap" else (29 if probe >= 6 else 0))
            n = t.slice.value
            return term(n + 35 if n != 4 else 74)
        if probe >= 3 and name == "Zeta":
            return term({3: 19, 5: 31}[t.slice.value])
        if name in ("Log", "Zeta"):
            return {}
        assert name in ("RePsi", "RePsiT", "ImPsi")
        j = t.slice.elts[0].value
        if not probe:
            return {}
        m = t.slice.elts[1].value
        if name == "ImPsi":
            return term(2 * (probe + 7 * (j + 1) + m)) if probe >= 2 else {}
        if probe >= 3:
            assert name != "RePsiT" or j == 0
            return term(
                2 * (probe + 11 * (j + 1) + m * m + (17 if name == "RePsiT" else 0))
            )
        return term(2 * (probe + 11 * (j + 1)))
    if isinstance(t, ast.BinOp):
        x = read(t.left)
        if isinstance(t.op, ast.Pow):
            return power(x, t.right.value)
        y = read(t.right)
        if isinstance(t.op, ast.Add):
            return add(x, y)
        if isinstance(t.op, ast.Sub):
            return add(x, y, -1)
        if isinstance(t.op, ast.Mult):
            return mul(x, y)
        if isinstance(t.op, ast.Div):
            return mul(x, power(y, -1))
    raise ValueError(t)


@lru_cache(None)
def load(value):
    global probe
    probe = value
    data = (
        Path(__file__).resolve().parent.parent
        / "data"
        / (
            "L_Flux_EccEq_PN_10_Inf_v3.txt"
            if probe < 12
            else "E_Flux_EccEq_PN_10_Inf_v2.txt"
        )
    ).read_bytes()
    assert hashlib.sha256(data).hexdigest() == (
        bg.SHA
        if probe < 12
        else "d0477cbbd4831d56d56a5452d22dc7d6eb5a9f33dd0116b0b3014976d889f1dc"
    )
    s = data.decode().split("SeriesData[v, 0, {")[1].rsplit("}", 1)[0]
    s = (
        s.replace("(1 - e^2)^(3/2)", "SqrtE^3")
        .replace("Log[(1 + Sqrt[1 - e^2])/2]", "LogH")
        .replace("Log[1 + Sqrt[1 - e^2]]", "(LogH+Log[2])")
        .replace("Log[281474976710656]", "(48*Log[2])")
        .replace("Log[1 - e^2]", "LogE")
        .replace("Sqrt[1 - e^2]", "SqrtE")
        .replace("^", "**")
    )
    return [
        read(ast.parse(v, mode="eval").body) for v in list(bg.split_outer(s, ","))[:21]
    ]


def parse(path):
    lines = Path(path).read_text().splitlines()
    p, t, seed, E = map(int, lines[0].split())
    values = [list(map(int, line.split())) for line in lines[1:]]
    assert len(values) in (20, 24, 42, 84, 92) and all(len(v) == E + 1 for v in values)
    return (p, t, seed, E), values


def expected(p, t, seed):
    q = 2 * t * pow(t * t + 1, -1, p) % p
    kap = (t * t - 1) * pow(t * t + 1, -1, p) % p
    out = [[0] * 11 for _ in range(21)]
    for j, entries in enumerate(load(seed)):
        for (e, a, k, s), c in entries.items():
            val = (
                c.numerator
                * pow(c.denominator, -1, p)
                * pow(q, a, p)
                * pow(kap, k, p)
                * pow(seed, s, p)
            )
            assert e % 2 == 0
            out[j][e // 2] = (out[j][e // 2] + val) % p
    return out


def compare(path):
    (p, t, seed, E), got = parse(path)
    expect = expected(p, t, seed)
    for i, row in enumerate(got[:21]):
        ds = [
            (j * 2, (x - y) % p)
            for j, (x, y) in enumerate(zip(row, expect[i]))
            if (x - y) % p
        ]
        print(i, len(ds), ds[:3])


if __name__ == "__main__":
    compare(sys.argv[1])
