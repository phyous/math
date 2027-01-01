"""Independent recurrence challenges for the Sidorenko residual estimate.

Use distance polynomials of the dual polar graph to recompute the full
kernel spectrum. Also bound the recursive expected critical debit for
both graphs, without a pathwise bound. Python 3.11+, no external packages.
"""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import prod

ORDERS = (
    "57 5B 7A 67 17 68 6C 6B 8C 8B 89 AB 4B 24 3B 49 34 29 23 03 09 3A 01 9C 1A 1C 19 13",
    "02 24 23 29 03 09 01 34 49 48 4B 89 19 9C 13 1C 8C 17 1A 3A 3B 7C 6C 68 8B 67 6B 56 57 5B 5A 7A AB",
)


def dual_polar(D, q):
    # [i]_q and the number of planes at dimension i.
    h = [(q**i - 1) // (q - 1) for i in range(D + 1)]
    planes = [0] + [h[i] * h[i - 1] // (q + 1) for i in range(1, D + 1)]
    size = prod(q**j + 1 for j in range(1, D + 1))
    # A Lagrangian moving to a neighbour at distance one changes its
    # distance i to the centre by +1,0,-1 in b_i,a_i,c_i ways.
    b = [q ** (i + 1) * h[D - i] for i in range(D + 1)]
    a = [(q - 1) * n for n in h]
    c = h
    assert all(sum(v) == b[0] for v in zip(a, b, c))

    X, Y = q ** (D - 2), q ** (D - 3)
    p = F(1, (q**D + 1) * (q ** (D - 1) + 1))
    eigs = [
        p * planes[D],
        p * h[D - 1] * 2 * X / (X + 1),
        p * (2 * q + 2) * X * Y / ((X + 1) * (Y + 1)),
    ] + [F(0)] * (D - 2)
    assert eigs[0] > eigs[1] > eigs[2] > 0
    assert eigs[1] * q ** (D + 1) < 4

    roots = set()
    for j in range(D + 1):
        # Verify the conjectured roots of the distance recurrence,
        # before evaluating the plane kernel in this representation.
        theta = q * h[D - j] - h[j]
        roots.add(theta)
        v = [1]
        for i in range(D):
            t = (theta - a[i]) * v[i]
            if i > 0:
                t -= b[i - 1] * v[i - 1]
            assert t % c[i + 1] == 0
            v.append(t // c[i + 1])
        assert (theta - a[D]) * v[D] == b[D - 1] * v[D - 1]
        assert sum(v) == (size if j == 0 else 0)
        radial = sum(x * n for x, n in zip(v, reversed(planes)))
        assert F(radial, size) == eigs[j], "dual polar recurrence disagrees with incidence eigenvalue"
    assert len(roots) == D + 1
    return len(roots)


def expected_debit(order, D):
    @cache
    def debit(X):
        if not X:
            return F(0)
        deg = Counter(v for e in X for v in e)
        Y = tuple(
            (a, b)
            for a, b in X
            if min(deg[a], deg[b]) >= 2 and deg[a] + deg[b] >= D + 2
        )
        if Y != X:
            return debit(Y)
        a, b = Y[0]
        assert deg[a] + deg[b] == D + 2
        # Either the first edge is absent at the first critical step,
        # or the square root averages the two deletion budgets.
        return max(
            debit(Y[1:]),
            1 + sum(debit(tuple(e for e in Y if v not in e)) for v in (a, b)) / 2,
        )

    X = tuple(tuple(int(v, 16) for v in e) for e in order.split())
    cost = debit(X)
    assert cost == F(5, 2)
    print(
        f"D={D}, edges={len(X)}, maximum expected debit <= {cost}, memo states={debit.cache_info().misses}"
    )


def main():
    dims = range(5, 46)
    primes = (3, 5, 7, 13, 37, 101, 1009)
    n = sum(dual_polar(D, q) for D in dims for q in primes)
    print(
        f"Exact distance-polynomial kernel checks: {n} eigenspaces across {len(dims) * len(primes)} parameter pairs"
    )
    for D, order in enumerate(ORDERS, 5):
        expected_debit(order, D)


if __name__ == "__main__":
    main()
