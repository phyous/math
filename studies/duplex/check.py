"""Finite tests of orbital cancellation, the two bands and postprocessing costs."""

from fractions import Fraction as Q
from math import acos, cos, pi, sin, sqrt
from random import Random


def bad_fraction(e, h):
    # E is eccentric anomaly. Use mean anomaly for time weighting.
    E = acos((1 - h) / (1 - e * h))
    return (E - e * sin(E)) / pi


def vel(e, mean):
    lo, hi = 0.0, 2 * pi
    for _ in range(53):
        x = (lo + hi) / 2
        if x - e * sin(x) < mean:
            lo = x
        else:
            hi = x
    # Evaluate the y velocity of a unit semimajor-axis Kepler ellipse.
    x = (lo + hi) / 2
    amp = sqrt(1 - e * e) / (1 - e)
    return 1 - sqrt(1 - e * e) * cos(x) / (1 - e * cos(x)) / amp


def orbits():
    for e in (0.0, 0.3, 0.6, 0.9, 0.99):
        N = 32768
        values = [vel(e, 2 * pi * (i + 0.5) / N) for i in range(N)]
        for i in range(1, 25):
            h = 2**-i
            f = bad_fraction(e, h)
            empirical = sum(v < h for v in values) / N
            assert abs(empirical - f) <= 1.01 / N
            if i == 24:
                assert abs(f / sqrt(h) / (sqrt(2) * (1 - e) ** 1.5 / pi) - 1) < 1.0e-6
    print("Time sublevels checked on five Kepler ellipses, 24 tolerances each.")
    for e in (0.0, 0.6, 0.9):
        print(e, [round(100 * bad_fraction(e, x / 100), 3) for x in (1, 4, 9, 16)])
    # Simultaneously avoid grazing intervals for two orbits. The second
    # may be faster. Phase and frequency on the two ends need not agree.
    rng = Random(1843)
    delta = 0.011
    eps = 1e-7
    for _ in range(5000):
        lost = 0
        for sign in (-1, 1):
            e = rng.uniform(0, 0.97)
            w = 1 if sign < 0 else 2 ** rng.uniform(0, 21)
            phi = rng.choice([0, rng.uniform(0, 2 * pi)])
            m, M = sorted([phi, phi + sign * w * delta])
            a = pi * bad_fraction(e, eps)

            def amount(t, a=a):
                periods, frac = divmod(t + a, 2 * pi)
                return periods * (2 * a) + min(frac, 2 * a)

            lost += (amount(M) - amount(m)) / (M - m)
        assert lost < 0.5
    print(
        "At least half the common shifts retained in 5,000 phase and frequency tests."
    )


def val(n):
    return (n & -n).bit_length() - 1


def band():
    # log2 V_n = b*n/p. Search with integer endpoints only.
    # Require margins of 2^200 in the original units.
    count = 0
    for b in (23, 37, 97, 107):
        for d in range(16):
            for x in range(11):
                j = 1 << x
                while j < 32:
                    j += 2 << x
                scale = 1 << j
                n0 = (5 * 23 * scale) // (32 * b) + 1
                n = n0 + ((1 << d) - n0) % (2 << d)
                assert val(n) == d and val(j) == x
                assert 5 * 23 * scale < 32 * b * n < 7 * 23 * scale
                assert 23 * (scale + 200) < 8 * b * n < 23 * (2 * scale - 200)
                count += 1
    ids = set()
    for y in range(9):
        for m in range(1, 33):
            for k in range(20):
                j = (1 << y) * (1 + (1 << (m + 1)) * (2 * k + 1))
                assert val(j) == y and val((j >> y) - 1) == m + 1
                assert j not in ids
                ids.add(j)
    print(count, "fixed scale searches and", len(ids), "trial indices decoded.")


def panels():
    # Exact finite model of the two envelopes and three partial functions.
    # M is an illustrative finite measure, not a universal law.
    N = 58
    M = [Q(1, (r + 1) * (r + 2)) for r in range(N)]
    P, Q2 = {}, {}
    for i in range(N):
        for j in range(N):
            P[i, j] = M[j] / 4 ** (i + 1) + M[i] / 4 ** (j + 1)
            Q2[i, j] = M[j] / 2 ** (i + 1) + M[i] / 2 ** (j + 1)
    assert sum(P.values()) < Q(2, 3) and sum(Q2.values()) < 2
    for f in (
        lambda i, j: i if i == j else None,
        min,
        lambda i, j: j if i == j % 2 else None,
        lambda i, j: i * N + j,
    ):
        pre = {}
        for i, j in P:
            z = f(i, j)
            if z is not None:
                pre.setdefault(z, []).append((i, j))
        for z, cells in pre.items():
            depth = min(min(c) for c in cells)
            a = sum(P[c] for c in cells)
            b = sum(Q2[c] for c in cells)
            assert a * 2 ** (depth + 1) <= b
        if f(1, 5) == 5:
            assert all(sum(P[c] for c in pre[z]) >= M[z] / 16 for z in range(N))
    print("Exact finite comparisons passed for four functions on a 58 by 58 table.")


if __name__ == "__main__":
    orbits()
    band()
    panels()
