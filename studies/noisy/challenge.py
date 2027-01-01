"""Independent checks for short lags, heat traces and a stochastic trial budget."""

import itertools
from fractions import Fraction as Q
from math import exp, expm1, log1p, sqrt
from random import Random


def short(t):
    # For t<=1, t^(1/4) * integral in section 6 = beta(1/2,1/4).
    # For 1<t<2, split at 1. Remove singularities by r=t sin²(theta)
    # or, equivalently, (t-r)/t=z^4 at the upper endpoint.
    def integral(a, b):
        # Integrate 4/(1-z^4)^.5 by z=1-x².
        N = 1024
        x0, x1 = sqrt(1 - b), sqrt(1 - a)
        val = 0
        for j in range(N):
            x = x0 + (x1 - x0) * (j + 0.5) / N
            z = 1 - x * x
            val += 8 / sqrt(1 + z + z * z + z**3)
        return (x1 - x0) * val / N

    if t <= 1:
        return integral(0, 1)
    if t >= 2:
        return 4
    return 4 * (t - 1) ** 0.25 + t ** (-0.25) * integral(
        (1 - 1 / t) ** 0.25, t ** (-0.25)
    )


def short_tests():
    beta = short(0.5)
    assert 5.2441 < beta < 5.2442
    # Integrating the two elementary kernel envelopes over the time lag
    # gives a uniform bound even for very large and very small sets.
    for i in range(-160, 161):
        size = 2.0**i
        split = size ** (2 / 3)
        pieces = 2 * sqrt(split) * size ** (1 / 3) + 2 * size / sqrt(split)
        assert abs(pieces / size ** (2 / 3) - 4) < 1.0e-12
    vs = [short(1 + i / 256) for i in range(257)]
    assert min(vs) >= 4 - 1.0e-8 and max(vs) <= beta + 1.0e-6
    print(
        f"Short-time endpoint factor bounded by {max(vs):.6f} on grid, 321 scale splits."
    )


def heat():
    # Dyadic frequencies. Each variance includes the exact heat factor.
    # Compare two summable HS tails with a nearby divergent long-time trace.
    for slope, bounded in ((0.75, False), (1.05, True), (1.5, True)):

        def variance(t, slope=slope):
            return sum(
                2.0 ** (-j * slope) * 2.0**j * -expm1(-2 * t * 2.0 ** (-2 * j)) / 2
                for j in range(160)
            )

        v = [variance(2.0**k) for k in range(0, 301, 4)]
        assert v == sorted(v)
        if bounded:
            assert v[-1] < 0.5 / (1 - 2.0 ** (1 - slope))
        else:
            assert v[-1] > 10**9
    print(
        "Heat trace at the low-frequency boundary checked with exact lag integration."
    )


def trials():
    # Good sets with noninteger offsets on a candidate survival path.
    rng = Random(930732)
    for _ in range(400):
        d = Q(rng.randrange(3, 23), 7)
        p = Q(rng.randrange(1, 90), 100)
        m = rng.randrange(2, 32)
        changes = sorted(
            {d * m * Q(rng.randrange(101), 100) for _ in range(35)} | {Q(0), d * m}
        )
        good = [(a, b) for a, b in itertools.pairwise(changes) if rng.random() < 0.5]
        offsets = sorted({x % d for x in changes} | {d})
        law = []
        for x, y in itertools.pairwise(offsets):
            u = (x + y) / 2
            count = sum(any(a <= u + j * d < b for a, b in good) for j in range(m))
            law.append(((y - x) / d, count))
        mean = sum(w * k for w, k in law)
        assert mean * d == sum(b - a for a, b in good)
        lam = -log1p(-float(p))
        bound = sum(float(w) * exp(lam * k) for w, k in law)
        assert exp(lam * float(mean)) <= bound * (1 + 1.0e-12)
    print("400 exact offset integrals and their exponential inequalities passed.")


if __name__ == "__main__":
    short_tests()
    heat()
    trials()
