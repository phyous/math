"""Exact lower bounds for every seven-leaf topology, allowing real branch points.

For terminal force vectors f[i], summing their dot products with terminal
positions equals the sum over directed tree edges of edge displacement
dotted with total force below the edge. Thus Euclidean dual feasibility
is an integer check for each clade. Zero-length and curved arcs are allowed.
Indices of sinks are zero-based. The root position is (0,0).
"""

from functools import cache
from itertools import product
from math import isqrt

X = [(5, 0), (9, 3), (12, 7), (12, 12), (9, 16), (5, 19), (0, 19)]
N = len(X)
FULL = (1 << N) - 1
T = [16 ** (2 * k) for k in reversed(range(N))] + [0]
M = [T[i] - T[i + 1] for i in range(N)]
UNIT = 300000000000
REFERENCE = 5 * sum(isqrt(x) for x in T)
V = [(a - x, b - y) for (a, b), (x, y) in zip(X, [(0, 0)] + X[:-1], strict=True)]


def dot(a, b):
    return sum(u * v for u, v in zip(a, b, strict=True))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b, strict=True))


@cache
def trees(mask):
    if mask & (mask - 1) == 0:
        return [(mask,)]
    res = []
    b = (mask - 1) & mask
    while b:
        if b & (mask & -mask):
            for l, r in product(trees(b), trees(mask ^ b)):
                res.append((mask,) + l + r)
        b = (b - 1) & mask
    return res


def calibration(f):
    allowed = set()
    for mask in range(1, FULL + 1):
        ids = [i for i in range(N) if mask & (1 << i)]
        total = [sum(f[i][k] for i in ids) for k in (0, 1)]
        if dot(total, total) <= UNIT**2 * sum(M[i] for i in ids):
            allowed.add(mask)
    return sum(dot(y, x) for y, x in zip(f, X, strict=True)), allowed


def forces(j, i):
    # Flow on each edge of a comb prefix, reducing suffix loads after i.
    g = []
    for k in range(j):
        base = isqrt(T[k])
        missing = 0 if j == N else T[j + 1] if k <= i else T[j]
        multiplier = UNIT * (T[k] - missing) // (5 * base)
        g.append(tuple(multiplier * x for x in V[k]))
    g.extend([(0, 0)] * (N + 1 - len(g)))
    f = [sub(g[k], g[k + 1]) for k in range(N)]
    if j < N:
        # A slightly inward transverse force for the reattached leaf j.
        dx, dy = V[i]
        a, b = sub(X[j], X[i])
        options = []
        for x in range(-60, 61):
            for y in range(-60, 61):
                if (x * x + y * y) * T[j] <= 60**2 * M[j] and x * dx + y * dy >= 8:
                    options.append((a * x + b * y, x, y))
        _, x, y = max(options)
        # Use truncation toward zero for negative components too.
        z = tuple(
            (1 if t >= 0 else -1) * (abs(t) * UNIT * isqrt(T[j]) // 60) for t in (x, y)
        )
        f[i] = sub(f[i], z)
        f[j] = z
    return f


def audit():
    value, allowed = calibration(forces(N, N))
    assert value == REFERENCE * UNIT
    alternatives = trees(FULL)
    assert len(alternatives) == 10395
    comb = tuple(FULL ^ ((1 << i) - 1) for i in range(N))
    combs = [tree for tree in alternatives if set(comb).issubset(tree)]
    assert len(set(alternatives)) == 10395 and len(combs) == 1
    assert allowed.issuperset(combs[0])
    certs = [calibration(forces(j, i)) for j in range(2, N) for i in range(j - 1)]
    worst = None
    for tree in alternatives:
        if set(comb).issubset(tree):
            continue
        lower = max((cost for cost, sets in certs if sets.issuperset(tree)), default=0)
        assert lower > REFERENCE * UNIT, (tree, lower / UNIT)
        worst = lower if worst is None else min(worst, lower)
    print(
        len(alternatives) - 1,
        "noncombs, lower bound",
        worst,
        "/",
        UNIT,
        "=",
        worst / UNIT,
    )
    print("Unrestricted optimal cost", REFERENCE)


if __name__ == "__main__":
    audit()
