# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0"]
# ///
"""Literal finite checks for the wheel calculation. Python >=3.10 and NumPy."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

import numpy as np


def subspaces(q, n, r, lag=False):
    """Unique reduced row echelon bases. Encode each space by its vector bit set."""
    for pivots in combinations(range(n), r):
        free = [
            (i, j)
            for i, p in enumerate(pivots)
            for j in range(p + 1, n)
            if j not in pivots
        ]
        for v in product(range(q), repeat=len(free)):
            b = [[int(j == p) for j in range(n)] for p in pivots]
            for (i, j), x in zip(free, v):
                b[i][j] = x
            if lag and any(
                sum(a[i] * c[r + i] - a[r + i] * c[i] for i in range(r)) % q
                for a, c in combinations(b, 2)
            ):
                continue
            mask = 0
            for coeff in product(range(q), repeat=r):
                index = sum(
                    (sum(z * row[j] for z, row in zip(coeff, b)) % q) * q**j
                    for j in range(n)
                )
                mask |= 1 << index
            assert mask.bit_count() == q**r
            yield mask


def gauss(n, t, q):
    return (
        0
        if t < 0 or t > n
        else prod(q ** (n - i) - 1 for i in range(t))
        // prod(q ** (i + 1) - 1 for i in range(t))
    )


def spoke(q, D):
    spaces = list(subspaces(q, D * 2, D, True))
    assert len(spaces) == prod(q**i + 1 for i in range(1, D + 1))
    V = (1 << q**D) - 1
    assert V in spaces
    dim = {q**i: i for i in range(D + 1)}
    spokes = [V & x for x in spaces]
    sizes = {}
    tests = 0
    for x, u in zip(spaces, spokes):
        a = dim[u.bit_count()]
        count = Counter((w, dim[(x & y).bit_count()]) for w, y in zip(spokes, spaces))
        for (w, s), m in count.items():
            k = (a, dim[w.bit_count()], dim[(u & w).bit_count()], s)
            assert sizes.setdefault(k, m) == m
        for k, m in sizes.items():
            if k[0] == a:
                for w in set(spokes):
                    if k[1:3] == (dim[w.bit_count()], dim[(u & w).bit_count()]):
                        assert count[w, k[3]] == m
                        tests += 1
    print(
        q,
        D,
        "pair stabilizer",
        len(spaces),
        "Lagrangians",
        len(sizes),
        "profiles",
        tests,
        "transition counts",
    )


def cyclic(q, D):
    levels = [list(subspaces(q, D, t)) for t in range(D + 1)]
    assert all(len(v) == gauss(D, t, q) for t, v in enumerate(levels))
    dim = {q**i: i for i in range(D + 1)}
    records = {}
    for a, b in product(range(D + 1), repeat=2):
        mat = np.array(
            [[dim[(u & v).bit_count()] for v in levels[b]] for u in levels[a]],
            dtype=np.int64,
        )
        records[a, b] = []
        for c in range(max(0, a + b - D), min(a, b) + 1):
            exact = (mat == c).astype(np.int64)
            downup = np.asarray([gauss(t, c, q) for t in range(D + 1)], dtype=np.int64)[
                mat
            ]
            num = int(exact[0].sum())
            den = int(downup[0].sum())
            assert min(num, den) > 0 and max(num, den) < 2000
            assert num == gauss(a, c, q) * gauss(D - a, b - c, q) * q ** (
                (a - c) * (b - c)
            )
            assert den == gauss(a, c, q) * gauss(D - c, b - c, q)
            assert np.all(exact.sum(axis=1) == num) and np.all(
                downup.sum(axis=1) == den
            )
            records[a, b].append((c, num, den, exact, downup))
    # Every cyclic product entry below fits signed int64 by the row sum bound.
    assert max(map(len, levels)) * 2000**4 < 2**63
    checks = unequal = 0
    for h in product(range(D + 1), repeat=4):
        for data in product(*(records[a, b] for a, b in zip(h, h[1:] + h[:1]))):
            c, num, den, exact, downup = zip(*data)
            tr_ex = int(np.trace(exact[0] @ exact[1] @ exact[2] @ exact[3]))
            tr_in = int(np.trace(downup[0] @ downup[1] @ downup[2] @ downup[3]))
            assert tr_ex <= tr_in
            unequal += tr_ex != tr_in
            # Independent open path propagation with fixed starting spoke.
            last = exact[0][0] @ exact[1] @ exact[2]
            assert F(int(last @ exact[3][:, 0]), prod(num[:3])) == F(
                tr_ex, prod(num)
            ) * F(num[3], len(levels[h[0]]))
            theory = F()
            for t in range(1 + min(min(c), D - max(h))):
                value = F(gauss(D, t, q) - gauss(D, t - 1, q))
                # Cyclically the half powers pair by adjacent rank slices:
                # the up and down steps across each level are equinumerous.
                for a, r in zip(h, c):
                    for i in range(r, a):
                        value *= F(
                            q**t * (q ** (i + 1 - t) - 1) * (q ** (D - i - t) - 1),
                            (q ** (i + 1) - 1) * (q ** (D - i) - 1),
                        )
                theory += value
            assert theory == F(tr_in, prod(den))
            checks += 1
    print(
        q,
        D,
        "cyclic profiles",
        checks,
        "strict unnormalized inclusion enlargements",
        unequal,
    )


if __name__ == "__main__":
    cyclic(2, 4)
    cyclic(3, 3)
    cyclic(3, 4)
    spoke(3, 3)
