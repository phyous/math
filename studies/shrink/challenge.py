"""Independent finite obstruction by a majorization identity, standard library."""

from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import isqrt


def roots(j):
    scale = 10**10
    a = isqrt(3 * j * scale**2)
    assert a * a <= 3 * j * scale**2 < (a + 1) ** 2
    return F(a, scale), F(a + 1, scale)


def diagonal(x):
    return sum((i + 1) * (a - b) ** 2 for i, (a, b) in enumerate(zip(x, x[1:] + [0])))


def main():
    d, ell, a = 6, 450, F(9, 10)
    m = (3**d - 1) // 2
    # y_i = sqrt(3 i) - sqrt(3 (i-1)). Bound its norm and weighted differences.
    hi = [roots(i)[1] - roots(i - 1)[0] for i in range(1, d + 1)]
    lo = [roots(i)[0] - roots(i - 1)[1] for i in range(1, d + 1)]
    assert all(x > y for x, y in zip(lo, hi[1:] + [0]))
    h = sum(x * x for x in hi)
    delta = sum(
        (i + 1) * (x - y) ** 2 for i, (x, y) in enumerate(zip(hi, lo[1:] + [0]))
    )
    assert h < F(43371, 10000) and delta < F(1396, 1000) ** 2
    r2 = F(m - d, ell) * (1 - a)
    assert r2 < F(283, 1000) ** 2
    assert F(2323, 1000) ** 2 < d * a < F(2324, 1000) ** 2
    # z^2 <= h + r*(z+sqrt(delta)), z >= sqrt(d a). Difference increasing here.
    gap = d * a - h - F(283, 1000) * (F(2324, 1000) + F(1396, 1000))
    assert gap > F(1, 100)
    tests = 0
    for xx in combinations_with_replacement(range(12), d):
        x = list(reversed(xx))
        # Weighted difference inequality using d nonnegative decrements.
        assert diagonal(x) <= sum(t * t for t in x)
        for y in ([5, 4, 3, 2, 1, 0], [9, 1, 1, 1, 1, 1], [2, 2, 2, 2, 2, 2]):
            # Verify summation by parts identity used before applying Cauchy.
            left = sum(s * s - t * t for s, t in zip(x, y))
            right = sum(
                (sum(x[:j]) - sum(y[:j]))
                * (x[j - 1] + y[j - 1] - (x + [0])[j] - (y + [0])[j])
                for j in range(1, d + 1)
            )
            assert left == right
            tests += 1
    print(m, "rows;", m * ell, "variables;", tests, "prefix tests; residual gap > 0.01")


if __name__ == "__main__":
    main()
