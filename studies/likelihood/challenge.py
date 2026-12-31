"""Independent stress checks for clipping, tilted covariance and score support."""

from fractions import Fraction as Q
from itertools import product
from math import sqrt, log, exp
from random import Random


def down():
    # Simulate nested upper roots and the final truncation inequality.
    rng = Random(842)
    count = 0
    for trial in range(200):
        f = [rng.random() ** 4 for _ in range(6)]
        g = [rng.random() ** 4 for _ in range(6)]
        f = [z / sum(f) for z in f]
        g = [z / sum(g) for z in g]
        count_obs = [rng.randrange(5) for _ in f]
        n = sum(count_obs)
        h = sqrt(sum((sqrt(u) - sqrt(v)) ** 2 for u, v in zip(f, g)))
        loglik = sum(c * log(v / u) for c, u, v in zip(count_obs, f, g))

        def transform(A):
            return [log(0.5 + 0.5 * a / sqrt(x)) for x, a in zip(f, A)]

        def mean(v):
            return sum(x * y for x, y in zip(f, v))

        def Z(v):
            return sum(c * y for c, y in zip(count_obs, v)) - n * mean(v)

        roots = [sqrt(v) for v in g]
        exact = transform(roots)
        assert mean(exact) <= -h * h / 4 + 1e-12
        assert loglik <= 4 * sum(c * y for c, y in zip(count_obs, exact)) + 1e-12
        upper = [float("inf")] * len(g)
        for j in range(20):
            e = h * 2 ** (-j)
            new = [min(y, x + e * rng.random() / sqrt(len(g))) for x, y in zip(roots, upper)]
            val = transform(new)
            assert Z(exact) <= Z(val) + n * e + 1e-11
            assert mean([(a - b) ** 2 for a, b in zip(val, exact)]) <= e * e + 1e-16
            if j:
                step = [u - v for u, v in zip(transform(upper), val)]
                assert min(step) >= 0
                assert mean([x * x for x in step]) <= 4 * e * e + 1e-16
            upper = new
            count += 1
    print("nested upper comparisons", count)


def mesh():
    # At integer lattice sites both off-diagonal quadratic exponents
    # and linear powers can be negative. Compare exact integer signs
    # after clearing monomial denominators, including ties.
    nums = (2, 3, 5, 7, 11)
    count = 0
    for i, j in product(range(-6, 7), repeat=2):
        powers = (i, j, i * i, i * j, j * j)
        y = Q(1)
        n = d = 1
        for a, p in zip(nums, powers):
            y *= Q(a) ** p
            n *= a ** max(p, 0)
            d *= a ** max(-p, 0)
        for h in [Q(1), y / 2, y, y * 2]:
            assert (y >= h) == (n * h.denominator >= d * h.numerator)
            count += 1
    print("cleared polynomial comparisons", count)


def clipping():
    # Bound both endpoints exactly in logarithmic scale and check variance
    # center location for moving means, including an extremely narrow box.
    count = 0
    for a1 in [0.001, 0.5, 4.0, 50.0]:
        A = 8 * (1 + a1)
        for M in [8, 16, 32, 64, 128, 256, 512, 1024]:
            L = M**8
            d = A / sqrt(L)
            if d >= 1:
                continue
            T = sqrt(2 * L + 10 * log(L))
            v = 2 / (1 + d)
            for m in (a1 / 2, a1):
                # L/2 is already subtracted to avoid catastrophic cancellation.
                ub = (
                    -0.5 * log(v)
                    - 0.5 * d * L
                    + 2.5 * (1 - d) * log(L)
                    + 0.5 * (1 + d) * m * T
                    - (1 + d) * m * m / 4
                )
                assert ub < -sqrt(L)
                assert (T - (1 + d) * m / d) * sqrt(d) > L**0.25
                count += 1
    print("cutoff extremes", count)


if __name__ == "__main__":
    down()
    mesh()
    clipping()
