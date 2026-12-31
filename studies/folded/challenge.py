# /// script
# requires-python = ">=3.12"
# dependencies = ["sympy==1.14.0"]
# ///
"""Independent determinant formula, phase gap and adversarial error coefficients."""

from itertools import combinations as cb, combinations_with_replacement as cbr
from collections import Counter
from math import ceil
import sympy as S

A, B, C, a, b, c, r, s, t = S.symbols("A B C a b c r s t")
Y = (
    S.Matrix([[a, 0, r, c], [0, A * a, C * c, s], [r, C * c, b, 0], [c, s, 0, B * b]])
    + S.ones(4) * t
)
cols = [x * y for x, y in cbr([a, b, c, r, s, t], 2)][:-1]
rows = []
for ij, kl in cbr(list(cb(range(4), 2)), 2):
    if (ij, kl) == ((0, 3), (1, 2)):
        continue
    det = S.expand(Y.extract(ij, kl).det())
    rows.append([det.coeff(z) for z in cols])
Z = S.Matrix(rows)
print("numeric", Z.subs({A: 2, B: 3, C: 4}).det())
D = S.factor(Z.det(method="domain-ge"))
print("symbolic", D, flush=True)
for lg in range(5, 15):
    n = 1 << lg
    d = n // 2

    def phase(idx):
        i = idx % n
        return min(i, n - i), (1 if i < d else -1) if i % d else 0

    def coeffs(terms):
        cc = Counter()
        for j in terms:
            i, s = phase(j)
            cc[i] += s
        return cc

    maxdeg = 0
    maxsum = 0
    minacc = 1 << 30
    for p in range(1, d, 2):
        L = 8 * lg
        qs = (
            list(range(1, n, 2))
            if L >= d
            else list(range(1, 2 * L, 2)) + [(q + 2 * p) % n for q in range(1, 2 * L, 2)]
        )
        keep = ceil(2 * d / 3) if L >= d else 7 * L // 4
        qsok = [q for q in qs if (p - q) % d and (p + q) % d]
        minacc = min(minacc, len(qsok) - keep)
        score = coeffs(k for q in qs for k in [p + q, p - q])
        maxsum = max(maxsum, sum(abs(v) for v in score.values()))
        assert sum(abs(v) for v in score.values()) <= (0 if L >= d else 2 * L)
        occurrences = Counter()
        for q in qsok:
            periods = [(q, -p - q), (q, p - q), (-q, -q, 2 * q)]
            occupied = {phase(j)[0] for terms in periods for j in terms}
            assert p not in occupied and d not in occupied and 0 not in occupied
            occurrences.update(occupied)
            for size in range(1, 4):
                for subset in cb(periods, size):
                    assert any(coeffs(j for ix in subset for j in ix).values())
        maxdeg = max(maxdeg, max(occurrences.values()))
    print(n, "min spare", minacc, "max degree", maxdeg, "full error norm", maxsum, flush=True)
    assert minacc >= 0 and (L >= d or maxdeg <= 16)
