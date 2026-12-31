"""Exact spherical cubature, with a second sign test using Sturm sequences."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement as cwr
from itertools import pairwise
from math import comb, factorial, prod

UPPER = {
    (4, 7): [0, 1, -7, 12, -15, 59, -218, 143, 208, -592, 1851],
    (5, 6): [1, -8, 19, -7, 55, -120, 583, -95, 56, 132],
    (28, 5): [0, 640, -640, -622, 744, -122, 273],
    (53, 4): [479, -138, 222, -7, 6],
}
LOWER = {
    (3, 8): [
        (0, 1),
        (1, 2),
        (1, 3),
        (1, 19),
        (2, F(1, 7)),
        (2, 1),
        (2, 5),
        (2, 6),
        (2, 22),
        (2, 23),
    ],
    (4, 6): [(0, 1), (1, 1), (1, 7), (2, F(1, 4)), (2, F(1, 3)), (2, 6), (2, 7), (3, 3), (3, 4)],
    (27, 5): [(0, 1), (1, 1), (7, F(1, 2)), (12, F(7, 2)), (13, 4), (24, 8), (26, 9)],
    (52, 4): [(14, 2), (15, 2), (49, 10), (51, F(21, 2)), (51, 11)],
}


def partitions(k, n):
    for r in range(1, min(k, n) + 1):
        for l in cwr(range(1, k + 1), r):
            if sum(l) == k:
                yield l


def falling(n, h):
    return prod(n - i for i in range(h))


def gauss(l):
    return prod(prod(range(1, 2 * t, 2)) for t in l)


def sphere(n, l):
    return F(gauss(l), prod(range(n, n + 2 * sum(l), 2)))


def orbit(n, point, l):
    # Evaluate a fixed monomial, using the positions left after a
    # uniform permutation. The exceptional coordinate may be absent.
    s, t = point
    r = len(l)
    assert 0 <= s < n and t > 0
    return (falling(s, r) + falling(s, r - 1) * sum(F(t) ** e for e in l)) / (
        falling(n, r) * F(s + t) ** sum(l)
    )


def weights(n, k, points):
    a = [[orbit(n, p, l) for p in points] + [sphere(n, l)] for l in partitions(k, n)]
    assert len(a) == len(points)
    for i in range(len(a)):
        j = next(j for j in range(i, len(a)) if a[j][i])
        a[i], a[j] = a[j], a[i]
        a[i] = [v / a[i][i] for v in a[i]]
        for j in range(len(a)):
            if i != j:
                a[j] = [v - a[j][i] * w for v, w in zip(a[j], a[i], strict=True)]
    w = [row[-1] for row in a]
    assert sum(w) == 1 and min(w) > 0
    for m in range(1, k + 1):
        for l in partitions(m, n):
            assert sum(t * orbit(n, p, l) for t, p in zip(w, points, strict=True)) == sphere(n, l)
    return w


def restricted(n, k, c, s):
    # Ordinary monomial symmetric functions in y_i = x_i^2.
    y = [0] * (k + 1)
    total = 0
    for l, w in zip(partitions(k, n), c, strict=True):
        r = len(l)
        v = Counter(l)
        den = prod(factorial(m) for m in v.values())
        total += w * (falling(n, r) // den) * gauss(l)
        y[0] += w * (falling(s, r) // den)
        for j, m in v.items():
            y[j] += w * (falling(s, r - 1) * m // den)
    return total, y


def lower_half(p):
    # P(X, X+Y) when p is in increasing powers of X.
    d = len(p) - 1
    return [sum(p[j] * comb(d - j, i - j) for j in range(i + 1)) for i in range(d + 1)]


def split(p, d):
    if min(p) >= 0:
        return 0, 1
    assert d > 0
    a, b = split(lower_half(p), d - 1)
    c, e = split(lower_half(p[::-1]), d - 1)
    return 1 + max(a, c), b + e


def trim(p):
    while p and p[-1] == 0:
        p.pop()
    return p


def divide(p, q):
    v = [F(0)] * (len(p) - len(q) + 1)
    u = [F(x) for x in p]
    while u and len(u) >= len(q):
        i = len(u) - len(q)
        v[i] = u[-1] / q[-1]
        for j, z in enumerate(q):
            u[i + j] -= v[i] * z
        trim(u)
    return v, u


def changes(seq):
    ns = [int(x > 0) for x in seq if x != 0]
    return sum(x != y for x, y in pairwise(ns))


def sturm(p):
    # Remove possible endpoint zeros and factors at 1. After this
    # the certificate has no positive real roots, even repeated ones.
    p = trim(p.copy())
    if not p:
        return
    while p[0] == 0:
        p = p[1:]
    while sum(p) == 0:
        p, r = divide(p, [1, -2, 1])
        assert not r
    assert p[0] > 0
    if len(p) == 1:
        return
    seq = [p, [i * p[i] for i in range(1, len(p))]]
    while True:
        _, r = divide(seq[-2], seq[-1])
        if not r:
            break
        seq.append([-x for x in r])
    assert changes(w[0] for w in seq) == changes(w[-1] for w in seq)


def corner_seven(n):
    r = (n + 9) // 6
    pts = [1, F(1, r), F(1, n)]
    mu = F(3, n + 2)
    q = F(15, (n + 2) * (n + 4))
    w = []
    for i, x in enumerate(pts):
        y, z = pts[i - 2], pts[i - 1]
        w.append((q - (y + z) * mu + y * z) / ((x - y) * (x - z)))
    assert min(w) >= 0 and sum(w) == 1
    assert sum(a * x for a, x in zip(w, pts, strict=True)) == mu
    assert sum(a * x * x for a, x in zip(w, pts, strict=True)) == q


if __name__ == "__main__":
    assert __debug__
    for (n, k), points in LOWER.items():
        w = weights(n, k, points)
        print(f"n={n}, degree {2 * k + 1}, minimum orbit mass {float(min(w)):.9g}")
        print(" ".join(map(str, w)))
    for (n, k), c in UPPER.items():
        rows = []
        for s in range(n):
            total, p = restricted(n, k, c, s)
            assert total < 0
            sturm(p)
            rows.append(split(p, 13))
        # Exclude the s=0 axis from the split counts in the table.
        print(
            f"n={n}, degree {2 * k}, scaled moment {total}, depth {max(rows)[0]}, leaves {sum(j[1] for j in rows[1:])}"
        )
    # Near misses for two naive proofs or certificates. A single class
    # does not test the others. Missing a narrow interval can flip signs.
    assert restricted(53, 4, [264, -76, 115, -3, 3], 14)[0] < 0
    p = restricted(53, 4, [264, -76, 115, -3, 3], 14)[1]
    assert p[0] > 0 and sum(p) > 0 and sum(v * F(1, 4) ** i for i, v in enumerate(p)) < 0
    for n in range(53, 500):
        corner_seven(n)
    print("All endpoint rules, nonnegative restrictions and degree-seven spot checks passed.")
