# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Challenge the D114 seam and reduced moments by full physical words at 4,5.
Run next to variance.py and its JSON data using python-flint 0.9.0.
"""

from itertools import product
from pathlib import Path
import sys

if len(sys.argv) > 1:
    sys.path.insert(0, sys.argv[1])
import variance
from flint import ctx


def direct(A, spins, m):
    d = A[0].nrows()
    charges = [(-1) ** ((h - (s - 1) // 2) % 2) for s in spins for h in range(s + 1)]
    assert len(charges) == d
    left = {
        i + j: (A[i[0]] * A[j[0]]).entries()
        for i in product(range(3), repeat=1)
        for j in product(range(3), repeat=1)
    }
    right = {}
    for seq in product(range(3), repeat=m - 2):
        y = A[seq[-1]]
        for j in reversed(seq[:-1]):
            y = A[j] * y
        right[seq] = y.transpose().entries()
    plain = {}
    pi = {}
    for a, x in left.items():
        for b, y in right.items():
            z = [sum(x[q] * y[q] for q in range(j * d, (j + 1) * d)) for j in range(d)]
            plain[a + b] = sum(z)
            pi[a + b] = sum(q * v for q, v in zip(charges, z))

    def measured(psi, twisted):
        z = f = s = 0
        for a, c in psi.items():
            hc = sum((a[j] - 1) * (a[j - 1] - 1) for j in range(m)) * c
            for j in range(m):
                for step in (-1, 1):
                    b = list(a)
                    b[j] += step
                    b[j - 1] -= step
                    if min(b) >= 0 and max(b) <= 2:
                        hc += (-1 if twisted and not j else 1) * psi[tuple(b)]
            z += c * c
            f += c * hc
            s += hc * hc
        return tuple(map(int, (z, f, s)))

    return measured(plain, False), measured(pi, True)


def main():
    ctx.prec = 16384
    variance.CASES = (4, 5)
    variance.LENGTHS = ()
    spins, idx, A = variance.trial()
    actual = {m: direct(A, spins, m) for m in variance.CASES}
    print(
        "direct",
        [(m, tuple(int(y) % 1000000009 for x in actual[m] for y in x)) for m in actual],
        flush=True,
    )
    forms = variance.words(A)
    # All input matrices are integers. At these lengths every compressed operation
    # stays exact at the indicated precision.
    ctx.prec = 1024
    sums = {(m, p): [0] * 3 for m in variance.CASES for p in range(2)}
    for k in range(max(spins) + 1):
        values = variance.block(*variance.compress(spins, idx, forms, k))
        for (m, p), row in sums.items():
            for j, y in enumerate(values[m]):
                assert y.is_exact()
                row[j] += (-1 if p and k % 2 else 1 if p else 2 * k + 1) * int(
                    y.unique_fmpz()
                )
        print("spin", k, flush=True)
    for (m, p), row in sums.items():
        assert tuple(row) == actual[m][p], (m, p)
    print("all 12 physical traces match exactly")


if __name__ == "__main__":
    main()
