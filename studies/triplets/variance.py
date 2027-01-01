# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Spin-one trial means and variances, with or without a pi seam.

All input tensors and highest-weight reductions are exact integers. Finite
matrix powers and traces use rigorous real balls from Arb in python-flint.
The output consists of 1e-12 intervals with lower endpoints given as integers.
"""

from functools import lru_cache
from itertools import product
from pathlib import Path
from math import comb
import json

from flint import fmpz_mat, arb_mat, ctx

ROOT = Path(__file__).resolve().parent
CASES = (56, 64)
LENGTHS = (512,)


def trial():
    f = json.loads((ROOT / "params114.json").read_text())
    spins = f["spins"]
    p = f["p"]
    labels = [(i, h) for i, x in enumerate(spins) for h in range(x + 1)]
    dim = len(labels)
    assert dim == 114 and all(x > 0 and x % 2 for x in spins)
    idx = {a: b for b, a in enumerate(labels)}
    matrices = [fmpz_mat(dim, dim) for i in range(3)]
    raising = fmpz_mat(dim, dim)
    lowering = fmpz_mat(dim, dim)
    for a, (i, h) in enumerate(labels):
        x = spins[i]
        if h < x:
            raising[a + 1, a] = 2 * (x - h)
        if h:
            lowering[a - 1, a] = h
        d = 2 * h - x
        for b, (j, k) in enumerate(labels):
            y = spins[j]
            if abs(x - y) > 2:
                assert p[i][j] == 0
                continue

            # Verify the tensor's virtual-spin commutators before compression.
            e = 2 * k - y
            if abs(d - e) > 2:
                continue
            s = 1 + (e - d) // 2
            if x < y:
                c = (
                    2 * (x + 1 - h) * (x + 2 - h),
                    2 * (h + 1) * (x + 1 - h),
                    (h + 1) * (h + 2),
                )
            elif x > y:
                c = (-2, 2, -1)
            else:
                c = (2 * (x + 1 - h), d, -h - 1)
            matrices[s][a, b] = c[s] * p[i][j]
    zero = fmpz_mat(dim, dim)
    for i, a in enumerate(matrices):
        assert raising * a - a * raising == (-2 * matrices[i - 1] if i else zero)
        assert lowering * a - a * lowering == (-2 * matrices[i + 1] if i < 2 else zero)
    return spins, idx, matrices


def bond():
    h = fmpz_mat(9, 9)
    for i, j in product(range(3), repeat=2):
        k = 3 * i + j
        h[k, k] = (i - 1) * (j - 1)
        for x in (-1, 1):
            if 0 <= i + x <= 2 and 0 <= j - x <= 2:
                h[k, k + 2 * x] = 1
    return h


def words(matrices):
    n = matrices[0].nrows()
    h = bond()
    products = [a * b for a in matrices for b in matrices]
    triples = [a * b for a in products for b in matrices]
    ident = fmpz_mat(3, 3)
    for i in range(3):
        ident[i, i] = 1

    def kron(x, y):
        m = y.nrows()
        return fmpz_mat(
            [
                [x[i // m, j // m] * y[i % m, j % m] for j in range(27)]
                for i in range(27)
            ]
        )

    def parts(x, words, q):
        flat = fmpz_mat(len(words), n * n, [a for w in words for a in w.entries()])
        rows = (x * flat).tolist()
        forms = {}
        for t, u, row in zip(product(range(3), repeat=q), words, rows, strict=True):
            left = [[int(y) for y in r] for r in u.tolist()]
            right = [[int(y) for y in row[k : k + n]] for k in range(0, n * n, n)]
            forms.setdefault(sum(t) - q, []).append((left, right))
        return forms

    a, b = kron(h, ident), kron(ident, h)
    return (
        parts(ident, matrices, 1),
        parts(h, products, 2),
        parts(h * h, products, 2),
        parts(a * b + b * a, triples, 3),
    )


def compress(spins, idx, forms, K):
    basis = []
    for i, j in product(range(len(spins)), repeat=2):
        x, y = spins[i], spins[j]
        if not abs(x - y) <= 2 * K <= x + y:
            continue
        r = K + (x - y) // 2
        basis.append(
            [
                (idx[i, r + t], idx[j, t], 2**t * comb(x - r, t))
                for t in range(x - r + 1)
            ]
        )

    # The first coefficient of each unnormalized highest vector equals one.
    charges = [d for x in spins for d in range(-x, x + 1, 2)]

    def entry(w, a, b, col):
        return sum(
            f * u[a][c] * v[b][d]
            for c, d, f in col
            for u, v in w.get((charges[c] - charges[a]) // 2, ())
        )

    rows = [(c[0][0], c[0][1]) for c in basis]
    return tuple(
        arb_mat([[entry(w, a, b, col) for col in basis] for a, b in rows])
        for w in forms
    )


def pair(a, b):
    return sum(x * y for x, y in zip(a.entries(), b.transpose().entries(), strict=True))


def block(T, O, B, C):
    @lru_cache(None)
    def power(n):
        if n == 1:
            return T
        return power(n // 2) * power(n - n // 2)

    @lru_cache(None)
    def insertion(n):
        if n == 1:
            return O
        i, j = n // 2, n - n // 2
        return insertion(i) * power(j) + power(i) * insertion(j)

    values = {}
    for m in CASES + LENGTHS:
        norm = pair(power(m // 2), power(m - m // 2))
        first = m * pair(O, power(m - 2))
        second = 0
        if m in CASES:
            second = m * (
                pair(B, power(m - 2))
                + pair(C, power(m - 3))
                + pair(O, insertion(m - 3))
            )
        values[m] = norm, first, second
    power.cache_clear()
    insertion.cache_clear()
    return values


def records():
    ctx.prec = 224
    spins, idx, matrices = trial()
    forms = words(matrices)
    sums = {(m, p): [0, 0, 0] for m in CASES + LENGTHS for p in range(2)}
    for k in range(max(spins) + 1):
        values = block(*compress(spins, idx, forms, k))
        for (m, p), row in sums.items():
            mult = (-1) ** k if p else 2 * k + 1
            for i, val in enumerate(values[m]):
                row[i] += mult * val
        print("Cleared spin", k, flush=True)

    def enclose(x):
        n = (x * 10**12).floor().unique_fmpz()
        assert n is not None, "increase working precision"
        return int(n)

    data = {}
    for (m, p), (z, a, b) in sums.items():
        assert z > 0, "norm"
        e = a / z
        row = [enclose(e)]
        if m in CASES:
            v = b / z - e * e
            assert v > 0, "variance"
            row.append(enclose(v))
        data[f"{m},{p}"] = row
    return data


EXPECTED = json.loads((ROOT / "means.json").read_text())

if __name__ == "__main__":
    assert records() == EXPECTED, "D114 means or variances"
    print("All ten enclosures verified")
