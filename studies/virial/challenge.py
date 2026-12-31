"""Independent degree-four Weyl product and strict low block proof."""

from fractions import Fraction as F
from itertools import combinations_with_replacement, product


def omega(i, j):
    return int(j - i == 3) - int(i - j == 3)


def sym(w, t):
    # E=0, a=7/10, d=3. All even moments are Gaussian up to
    # degree four except for the fourth pure position moments.
    if any(w.count(i) % 2 for i in range(6)):
        return F()
    if not w:
        return F(1)
    if len(w) == 2:
        return t
    assert len(w) == 4
    factor = 3 if len(set(w)) == 1 else 1
    if max(w) < 3:
        return factor * (23 * t * t - 3) / 35
    return factor * t * t


def gram(u, v, t):
    # rephase by i^{number of momenta} so all entries become real
    a = sum(x >= 3 for x in v) - sum(x >= 3 for x in u)
    b = [sym(u + v, t), F(), F()]
    for i, x in enumerate(u):
        for j, y in enumerate(v):
            b[1] += omega(x, y) * sym(u[:i] + u[i + 1 :] + v[:j] + v[j + 1 :], t) / 2
    if len(u) == len(v) == 2:
        for i in range(2):
            b[2] += F(omega(u[0], v[i]) * omega(u[1], v[1 - i]), 4)
    assert all(not c or (a + j) % 2 == 0 for j, c in enumerate(b))
    return sum(c * (1 if (a + j) % 4 == 0 else -1) for j, c in enumerate(b))


def low(t):
    mm = [w for d in range(3) for w in combinations_with_replacement(range(6), d)]
    M = [[gram(u, v, t) for v in mm] for u in mm]
    assert M == list(map(list, zip(*M)))
    assert len(mm) == 28
    piv = []
    for j in range(len(M)):
        q = M[j][j]
        if q <= 0:
            return j, q
        piv.append(q)
        for i in range(j + 1, len(M)):
            for h in range(j + 1, len(M)):
                M[i][h] -= M[i][j] * M[j][h] / q
    return len(piv), min(piv)


def radial(t):
    def val(q, p):
        return sym(tuple(q) + tuple(j + 3 for j in p), t)

    assert sum(val((), [i, i]) - val([i, i], ()) for i in range(3)) == 0
    for i, j in combinations_with_replacement(range(3), 2):
        dep = sum(val([k, j], [i, k]) + val([k, i], [j, k]) for k in range(3))
        diff = sum(val([i, j], [k, k]) - val([i, j, k, k], ()) for k in range(3))
        assert -dep - 7 * diff + 3 * (i == j) == 0


for t in map(F, [1, 2, 3, 4, 5, 6, 7, 10, 20, 40, 100]):
    radial(t)
    print(t, low(t))


def scaled(t, u, v):
    n = len(u) + len(v)
    if n % 2:
        return F()
    return gram(u, v, F(t)) / F(t) ** (n // 2)


def bernstein(u, v):
    # Quadratic in h=1/t on [0,1/3]. Interpolate at t=3,6,9.
    y, z, w = [scaled(t, u, v) for t in (3, 6, 9)]
    # values at 1,1/2,1/3 in x=3h
    b0 = F(1, 2) * y - 4 * z + F(9, 2) * w
    b1 = 2 * z - (b0 + y) / 2
    b2 = y
    x = F(3, 5)
    assert (1 - x) ** 2 * b0 + 2 * x * (1 - x) * b1 + x * x * b2 == scaled(5, u, v)
    return b0, b1, b2


def check_all():
    mm = [w for d in range(3) for w in combinations_with_replacement(range(6), d)]
    table = [[bernstein(u, v) for v in mm] for u in mm]
    for b in range(3):
        M = [[a[b] for a in row] for row in table]
        piv = []
        for j in range(len(M)):
            q = M[j][j]
            assert q > 0
            piv.append(q)
            for i in range(j + 1, len(M)):
                for h in range(j + 1, len(M)):
                    M[i][h] -= M[i][j] * M[j][h] / q
        print("Bernstein control", b, "smallest pivot", min(piv))


check_all()
