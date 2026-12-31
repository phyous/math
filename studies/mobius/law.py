# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0", "scipy==1.18.1", "python-flint==0.9.0"]
# ///
"""Test the proposed continuum distribution without using a finite transfer matrix.
Arb interval signs and bisection. The percolation identification is conditional."""

from flint import arb, ctx
from math import ceil
from pathlib import Path
import csv
from scipy.stats import binomtest

ctx.dps = 90
A = arb
one = A(1)


def distribution(r):
    u = (-A.pi() / (3 * r)).exp()
    # Root x_n is in (c_(4n-5),c_(4n-3)), except that the first left endpoint is zero.
    # Evaluate the bilateral theta sum, grouped by j and -1-j, via its three term recurrence.
    m = 1
    while not u ** (4 * m - 1) / (1 - u**4) < A("1e-15"):
        m += 1
    cap = m + ceil(12 * r**0.5) + 2
    w = [u ** (j * (2 * j - 1)) + u ** ((j + 1) * (2 * j + 3)) for j in range(cap + 1)]

    def val(v):
        a = one
        b = v - 1
        L = abs(v) + 1
        z = w[0]
        for j in range(1, cap + 1):
            z += b * w[j]
            a, b = b, v * b - a
        k = cap + 1
        ratio = L * u ** (4 * k + 1)
        assert ratio < 1
        err = 2 * L**k * u ** (k * (2 * k - 1)) / (1 - ratio)
        return z + A(0, err)

    def c(j):
        return u**j + u ** (-j)

    assert val(A(0)) > 0
    probs = []
    for n in range(1, m + 1):
        left = c(4 * n - 5) if n > 1 else A(0)
        right = c(4 * n - 3)
        s = (-1) ** (n - 1)
        assert val(-left) * s > 0 and val(-right) * s < 0
        for _ in range(69):
            mid = (left + right) / 2
            z = val(-mid) * s
            if z > 0:
                left = mid
            elif z < 0:
                right = mid
            else:
                raise ArithmeticError(("undecidable", r, n, mid, z))
        b = one / (1 + left.union(right))
        assert b > 0 and b < A(".5")
        probs.append(b)
    assert all(a > b for a, b in zip(probs, probs[1:]))
    poly = [one]
    for p in probs:
        poly = [(1 - p) * a + p * b for a, b in zip(poly + [A(0)], [A(0)] + poly)]
    # TV distance to the infinite law is at most its omitted mean.
    bound = u ** (4 * m - 1) / (1 - u**4)
    for v in (-1, 0, 1):
        x = val(A(v)) / val(one)
        t = sum(a * v**j for j, a in enumerate(poly))
        assert abs(x - t) < A("2.1e-15")
    odds = one - val(A(0)) / val(one)
    print("aspect", r, "roots", m, "tail upper", float(bound.upper()))
    print("first four Bernoulli probabilities", *[round(float(x.mid()), 12) for x in probs[:4]])
    print("at least one", odds.str(17), "first zero", (1 - 1 / probs[0]).str(15))
    # Choose the binomial likelihood at the rounded midpoint as a diagnostic.
    P = [*poly[:7], sum(poly[7:])]
    assert all(p.rad() < A("1e-16") for p in P)
    return [float(p.mid()) for p in P]


P = {r: distribution(r) for r in [1, 2, 4, 8]}
alltests = []
for row in csv.reader(open(Path("sample.csv"))):
    if row[0] == "exact" and row[1:3] == ["3", "3"]:
        d, c, b, a = map(int, row[4:8])
        disc = 18 * a * b * c * d - 4 * b**3 * d + b * b * c * c - 4 * a * c**3 - 27 * a * a * d * d
        print("3 x 3 polynomial discriminant", disc)
        assert disc < 0
    if row[0] != "mc":
        continue
    W, L, trials = map(int, row[1:4])
    n = list(map(int, row[4:]))
    assert len(n) == 8 and sum(n) == trials and W % L == 0
    for j, (y, p) in enumerate(zip(n, P[W // L])):
        alltests.append((binomtest(y, trials, p).pvalue, W, L, j, p, y / trials))
assert len(alltests) == 64
print("most extreme cell under a common-limit null", min(alltests))
print("Bonferroni across 64 marginal comparisons", min(1, len(alltests) * min(alltests)[0]))
