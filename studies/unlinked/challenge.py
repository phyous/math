"""An independent exact check of large fibers with unlike predictors.
No floating comparisons for the characteristic exponent or boundary gap.
"""

from fractions import Fraction as F
from itertools import permutations, product
from math import isqrt

# Multipliers j^3 * 10^(-11), exponent 5. Compare with c=0.66 * 10^(-11).
# Minimizing squared coefficients x proportional to 1,1/4,1/9.
CENTER = (F(36, 49), F(9, 49), F(4, 49))
LEVEL = F(33, 50)
DEN = 1 << 180


def sign(x):
    assert all(y >= 0 for y in x) and sum(x) == 1
    lo = hi = F(0)
    for j, y in enumerate(x, 1):
        z = isqrt((DEN * DEN * y.numerator) // y.denominator)
        lo += j**3 * y * y * z / DEN
        hi += j**3 * y * y * (z + 1) / DEN
    assert hi < LEVEL or LEVEL < lo
    return -1 if hi < LEVEL else 1


def exponents():
    # Squared cutoffs from the full simplex and the best proper face.
    assert F(36, 49) ** 3 < LEVEL**2 < F(4, 5) ** 3
    assert sign(CENTER) < 0
    # Distinct directions towards the first two coordinates' edge.
    # The resulting sorted coefficient multisets must also be distinct.
    brackets = []
    for i in range(1, 101):
        edge = (F(i, 101), F(101 - i, 101), F(0))

        def point(t, edge=edge):
            return [(1 - t) * u + t * v for u, v in zip(CENTER, edge, strict=True)]

        a, b = F(0), F(1)
        assert sign(point(b)) == 1
        for _ in range(50):
            mid = (a + b) / 2
            if sign(point(mid)) > 0:
                b = mid
            else:
                a = mid
        assert sign(point(a)) < 0 < sign(point(b))
        pairs = [sorted(pair) for pair in zip(point(a), point(b), strict=True)]
        low = sorted(p[0] for p in pairs)
        high = sorted(p[1] for p in pairs)
        assert low[0] > 0
        for l, r in brackets:
            assert any(high[j] < l[j] or low[j] > r[j] for j in range(3))
        brackets.append((low, high))
    print("Disjoint sorted magnitude boxes on one 5th-power level", len(brackets))


def distinct_blocks():
    # Exact convolution of the discrete offsets of the Gaussian mixtures.
    # First zeros recover the geometric scales. Enumerate all possible
    # placements of the three blocks among those scales.
    sizes = [1, 2, 3]
    t = F(1, 4)

    def offsets(scales):
        return sorted(
            sum(a * b for a, b in zip(scales, signs, strict=True))
            for signs in product((-1, 1), repeat=len(scales))
        )

    target = [t**i for i in range(sum(sizes))]
    wanted = offsets(target)
    answers = set()
    count = 0
    for x in product(range(6), repeat=3):
        blocks = [
            [t ** (i + j) for j in range(m)] for i, m in zip(x, sizes, strict=True)
        ]
        if sorted([y for block in blocks for y in block]) != sorted(target):
            continue
        assert offsets([y for block in blocks for y in block]) == wanted
        count += 1
        answers.add(tuple(sorted(sum(a * a for a in block) for block in blocks)))
    assert count == len(answers) == 6
    # More unequal block orders, arbitrary-precision squared magnitudes.
    for n in range(1, 8):
        patterns = set()
        for order in permutations(range(1, n + 1)):
            start = 0
            v = []
            for length in order:
                v.append(t ** (2 * start) * (1 - t ** (2 * length)) / (1 - t**2))
                start += length
            key = tuple(sorted(v))
            assert key not in patterns
            patterns.add(key)
        print("Distinct absolute profiles", n, len(patterns))


if __name__ == "__main__":
    exponents()
    distinct_blocks()
