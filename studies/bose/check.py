"""Finite Bose occupations and cycles, then two evaluations of the plane heat trace."""

from fractions import Fraction as Q
from itertools import permutations, product
from math import factorial, prod

import mpmath as mp


def cyclemax(p):
    seen = set()
    best = 0
    for k in range(len(p)):
        if k not in seen:
            a = k
            n = 0
            while a not in seen:
                seen.add(a)
                a = p[a]
                n += 1
            best = max(best, n)
    return best


def restricted(count, bound):
    """1/n! times the number of permutations with cycles shorter than bound."""
    coef = [Q(1)] + [Q(0)] * count
    for l in range(1, bound):
        out = coef[:]
        for i in range(count + 1):
            for b in range(1, (count - i) // l + 1):
                out[i + b * l] += coef[i] / (l**b * factorial(b))
        coef = out
    return coef


def multiply(a, b):
    return [sum(a[j] * b[i - j] for j in range(i + 1)) for i in range(len(a))]


def exact():
    N = 7
    q = [Q(1, 2), Q(1, 3), Q(1, 4)]
    direct = [
        [
            sum(cyclemax(p) < l for p in permutations(range(n))) * Q(1, factorial(n))
            for n in range(N + 1)
        ]
        for l in range(1, N + 2)
    ]
    for l, row in enumerate(direct, 1):
        assert row == restricted(N, l)
        for n, a in enumerate(row):
            # Exact first-moment upper bound and the single-long-cycle equality range.
            h = sum((Q(1, j) for j in range(l, n + 1)), Q(0))
            assert 1 - a <= h
            if 2 * l > n:
                assert 1 - a == h
    occup = [
        (t, prod(r**n for n, r in zip(t, q)))
        for t in product(range(N + 1), repeat=3)
        if sum(t) <= N
    ]
    z = sum(w for t, w in occup)
    for k, l in product(range(1, N + 2), repeat=2):
        # Occupations and all permutations inside each excited mode.
        fine = sum(
            w * prod(direct[l - 1][n] for n in t) for t, w in occup if max(t) < k
        )
        # Independent exponential generating functions, then restriction at total N.
        fac = restricted(N, l)
        coeff = [Q(1)] + [Q(0)] * N
        for r in q:
            coeff = multiply(
                coeff, [r**n * fac[n] if n < k else Q(0) for n in range(N + 1)]
            )
        assert sum(coeff) == fine
        if (k, l) == (5, 3):
            print("joint, N=7", fine / z, float(fine / z))
            chosen = fine / z
        if (k, l) == (5, 8):
            A = fine / z
        if (k, l) == (8, 3):
            B = fine / z
    print("product at finite size", float(A * B))
    assert chosen != A * B
    print(
        len(occup), "occupations, 64 thresholds, all permutations through seven letters"
    )


mp.mp.dps = 42
C = mp.sqrt(mp.pi) / 8


def trace(t):
    """e^(t/4) t^(3/2) times the heat trace per unit area of the plane."""
    h = mp.sqrt(t)
    a = (
        h
        / (2 * mp.pi)
        * mp.quad(
            lambda u: mp.exp(-u * u) * u * mp.tanh(mp.pi * u / h), [0, 1, 4, mp.inf]
        )
    )
    b = (
        mp.quad(
            lambda u: mp.exp(-u * u) / mp.cosh(mp.pi * u / h) ** 2, [0, 1, 4, mp.inf]
        )
        / 4
    )
    assert abs(a - b) < mp.mpf("1e-37")
    return a


def calibration():
    # beta=4. Constants below use the continuum density, not an observed surface.
    beta = mp.mpf(4)

    def f(r):
        return r * mp.tanh(mp.pi * r) / (2 * mp.pi)

    def occ(r):
        return 1 / mp.expm1(beta * (mp.mpf(1) / 4 + r * r))

    dens = mp.quad(lambda r: f(r) * occ(r), [0, 1, mp.inf])
    var = mp.quad(lambda r: f(r) * occ(r) * (1 + occ(r)), [0, 1, mp.inf])
    print("density and variance per area", float(dens), float(var))
    assert var > dens > 0
    last = 0
    for k in (32, 256, 4096):
        # The predicted mean number of occupations >= k is set to one.
        t = beta * k
        r = trace(t) / C
        assert last < r < 1
        last = r
        logV = t / 4 + mp.mpf("1.5") * mp.log(t) - mp.log(C)

        def logtail(l, logV=logV):
            return (
                logV
                + mp.log(C)
                - l
                - mp.mpf("1.5") * mp.log(beta * l)
                - mp.log(l * (1 - mp.exp(-1)))
            )

        m = k
        while logtail(m - 1) <= 0:
            m -= 1
        assert logtail(m) <= 0 < logtail(m - 1)
        overlap = (k - m + 1 + 1 / mp.expm1(1)) / m
        # Expected cycle count per unit area above m by summing the geometric tail
        # under the integral, transformed to s = sqrt(beta*m)*r.
        u = beta * m

        # Direct finite sum for the Lerch series avoids evaluating a special
        # function at large m. The omitted relative tail is below e^-64.
        def weights(s, m=m, u=u):
            x = mp.exp(-1 - s * s / m)
            v = mp.mpf(0)
            for j in reversed(range(64)):
                v = 1 / mp.mpf(m + j) + x * v
            return mp.exp(-s * s) * s * mp.tanh(mp.pi * s / mp.sqrt(u)) * v

        integral = mp.quad(weights, [0, 1, 4, 12])
        cycle = mp.exp(logV - m) * integral / (2 * mp.pi * u)
        ratio = cycle / mp.exp(logtail(m))
        assert (trace(u) / C) * (1 - mp.exp(-1)) < ratio < 1
        print(
            "k,m",
            k,
            m,
            "occupation ratio, cycle ratio, overlap factor",
            *(round(float(v), 8) for v in (r, ratio, overlap)),
        )
    # A single soft mode violates the constant edge formula without a uniform gap.
    print("soft-mode exceedance", float(mp.exp(-4)))
    assert 0 < mp.exp(-4) < 1


if __name__ == "__main__":
    exact()
    calibration()
