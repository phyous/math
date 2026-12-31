"""Exact finite checks for a universal rank-correlation repair. Standard library."""

from fractions import Fraction as F
from itertools import product
from math import isqrt


def root_up(x):
    """One-sided square root bound."""
    q = 10**10
    a = isqrt(x * q * q)
    if a * a != x * q * q:
        a += 1
    assert a * a >= x * q * q
    return F(a, q)


def root_lo(x):
    q = 10**10
    return F(isqrt(x * q * q), q)


def directions(d):
    for v in product([-1, 0, 1], repeat=d):
        if any(v) and next(z for z in v if z) == 1:
            yield v


def frame():
    d = 6
    rows = list(directions(d))
    m, copies = len(rows), 1000
    assert m == 364
    # V^T V of unit rows, without approximating any square roots.
    G = [
        [sum(F(v[i] * v[j], sum(x * x for x in v)) for v in rows) for j in range(d)]
        for i in range(d)
    ]
    assert all(G[i][j] == F(m, d) * int(i == j) for i in range(d) for j in range(d))
    H = sum((root_up(j) - root_lo(j - 1)) ** 2 for j in range(1, d + 1))
    assert H < F(1446, 1000)
    # All prefixes of every order and orientation are included, up to sign.
    complete = {v for r in rows for v in [r, tuple(-x for x in r)]}
    assert len(complete) == 3**d - 1
    # Stress the supporting inequality on the grid of decreasing positive parts.
    from itertools import combinations_with_replacement

    tests = 0
    for x in combinations_with_replacement(range(10), d):
        total = sum(t * t for t in x)
        support_sq = max(F(sum(x[-i:]) ** 2, i) for i in range(1, d + 1))
        assert total <= support_sq * H
        tests += 1
    a = F(9, 10)
    left = d * a / H
    assert F(m - d, copies) * (1 - a) < F(190, 1000) ** 2
    assert root_up(3) < F(1733, 1000)
    right = (F(1733, 1000) + F(190, 1000)) ** 2
    assert left > F(373, 100) > F(370, 100) > right
    print(m, "directions,", m * copies, "variables,", tests, "grid checks")
    print("At 90 percent the left square exceeds 3.73 and the right is below 3.70")


def masks():
    # Each x_i represents one signed component of H_i W_i. Summing the
    # formula over components gives the squared Hilbert space norm.
    trials = assignments = nonzero = 0
    for x in [(3, -1, 2, -4, 0), (-1, -1, 3, 5, -2), (0, 4, -3, 0, 5)]:
        n = len(x)
        for bins in range(1, 5):
            for flagged in product([False, True], repeat=n):
                j = sum(flagged)
                bad_sum = sum(xi for xi, f in zip(x, flagged) if f)
                bad_sq = sum(xi * xi for xi, f in zip(x, flagged) if f)
                good_sq = sum(xi * xi for xi, f in zip(x, flagged) if not f)
                grouped = [[0, 0] for _ in range(bins + 1)]
                for ids in product(range(bins), repeat=n):
                    occupied = {i for i, f in zip(ids, flagged) if f}
                    loss = sum(xi for xi, i in zip(x, ids) if i in occupied)
                    g = grouped[len(occupied)]
                    g[0] += 1
                    g[1] += loss * loss
                    assignments += 1
                vacant = 0
                for occupied, (count, ss) in enumerate(grouped):
                    if not count:
                        continue
                    p = F(occupied, bins)
                    predicted = (p * sum(x) + (1 - p) * bad_sum) ** 2 + p * (
                        1 - p
                    ) * good_sq
                    assert count * predicted == ss
                    ceiling = (
                        2 * p * sum(x) ** 2
                        + 2 * (1 - p) ** 2 * j * bad_sq
                        + p * good_sq
                    )
                    assert predicted <= ceiling
                    vacant += count * (1 - p) ** 2
                    nonzero += int(sum(x) != 0 and 0 < p < 1)
                    trials += 1
                assert vacant <= bins**n * F(bins - 1, bins) ** j
                assert j * vacant <= bins**n * bins
    assert nonzero
    print(
        assignments,
        "assignments,",
        trials,
        "occupied-bin cases,",
        nonzero,
        "with nonzero total and partial deletion",
    )


if __name__ == "__main__":
    frame()
    masks()
