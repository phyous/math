"""Elementary checks of the local correction and finite diffraction laws."""

from cmath import exp
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, cos, gcd, isqrt, log, pi, prod, sqrt


def prime_factors(limit):
    factors = [[] for _ in range(limit + 1)]
    for p in range(2, limit + 1):
        if not factors[p]:
            for i in range(p, limit + 1, p):
                factors[i].append(p)
    return factors


def angular(q, l, ps, correction=True):
    return prod(
        4 * cos(pi * ((l * pow(q // p, -1, p) if correction else l) % p) / p) ** 2 for p in ps
    )


def weight(p):
    return F(4, (p * p - 2) ** 2)


def allowed(q):
    return [(x, y) for x, y in product(range(q), repeat=2) if gcd(x, y, q) == gcd(x - 1, y, q) == 1]


def direct_tests(factors):
    total = 0
    for q in (2, 3, 5, 6, 7, 10, 14, 15, 21, 30, 35, 42, 55, 66, 70):
        ps = factors[q]
        cells = allowed(q)
        assert len(cells) == prod(p * p - 2 for p in ps)
        roots = [exp(-2j * pi * k / q) for k in range(q)]
        # The explicit finite transform, including all residue pairs for q<=15.
        for l, k in product(range(q), repeat=2):
            if gcd(l, k, q) != 1 or (q > 15 and k > 2):
                continue
            got = abs(sum(roots[(l * x + k * y) % q] for x, y in cells)) ** 2
            assert abs(got - angular(q, l, ps)) < 3e-10
            if len(ps) == 1:
                assert abs(got - angular(q, l, ps, False)) < 3e-10
            total += 1
    q = 15
    cells = allowed(q)
    col = [sum(x == j for x, y in cells) for j in range(q)]
    diff = [sum(col[x] * col[(x + j) % q] for x in range(q)) for j in range(q)]
    phi = [1, -1, 0, 1, -1, 1, 0, -1, 1]

    def reduce(values):
        a = values[:]
        for i in range(len(a) - 1, 7, -1):
            for j, c in enumerate(phi):
                a[i - 8 + j] -= c * a[i]
        return a[:8]

    proposed = [0] * q
    published = [0] * q
    proposed[0] = published[0] = 2
    proposed[6] = proposed[9] = published[3] = published[12] = 1
    assert reduce(diff) == reduce(proposed) != reduce(published)
    print(total, "Fourier checks, local period 15", len(cells), "cells", col)
    a, b = (3 - sqrt(5)) / 2, (3 + sqrt(5)) / 2
    print("Direct and printed squared numerator at 1/15", a, b, "factor", b / a)
    assert abs(angular(15, 1, [3, 5]) - a) < 1e-14
    assert abs(angular(15, 1, [3, 5], False) - b) < 1e-14


def mixture():
    # Verify the positive comb expansion, exactly, even though W_2 = 1.
    ps = (2, 3, 5, 7, 11, 13)
    subsets = [set(t) for j in range(len(ps) + 1) for t in combinations(ps, j)]
    masses = [prod(weight(p) if p in s else 1 - weight(p) for p in ps) for s in subsets]
    assert sum(masses) == 1
    for selected in subsets:
        q = prod(selected)
        assert sum(a for a, s in zip(masses, subsets) if q and prod(s) % q == 0) == prod(
            weight(p) for p in selected
        )
    # Gaussian integrals of positive combs at a finite list of scale factors.
    for X in (2, 8, 32):

        def gauss(j, n, X=X):
            return exp(-((X * j / n) ** 2)).real

        from_mixture = sum(
            float(a) * sum(gauss(j, prod(s)) for j in range(1, 12 * prod(s) // X + 1))
            for a, s in zip(masses, subsets)
        )
        reduced = sum(
            float(prod(weight(p) for p in s))
            * sum(
                gauss(j, prod(s)) for j in range(1, 12 * prod(s) // X + 1) if gcd(j, prod(s)) == 1
            )
            for s in subsets
        )
        assert abs(from_mixture - reduced) < 1e-11
    print("All 64 finite comb masses and three truncated Gaussian sums agree")


def local_checks():
    # Multiply the degree-four truncations of the proposed Euler factors.
    def poly(j, a):
        return [(-1) ** (u // j) * comb(a, u // j) if u % j == 0 else 0 for u in range(5)]

    def mul(a, b):
        return [sum(a[j] * b[i - j] for j in range(i + 1)) for i in range(5)]

    assert mul([1, 4, 0, 0, 0], mul(poly(1, 4), poly(3, 20))) == mul(poly(2, 10), poly(4, 60))
    # Average the three-factor phase over all input residues modulo p².
    for p in (3, 5, 7, 11):
        counts = [0] * p
        for a, b, c in product(range(p * p), repeat=3):
            q = a * b * c
            if q % (p * p) == 0:
                continue
            counts[0 if q % p else pow(q // p, -1, p)] += 1
        assert counts[0] == (p * p - p) ** 3
        assert all(v == 3 * (p * p - p) ** 2 for v in counts[1:])
        mean = sum(v * cos(pi * j / p) ** 2 for j, v in enumerate(counts)) / p**6
        assert abs(mean - (1 - 1 / p) ** 3 * (1 + 3 * (p - 2) / (2 * (p - 1) * p))) < 1e-14
    print("Euler expansion and prime-square residue tests passed")


def window(X, factors):
    # In X<q<sqrt(2) X exactly four nonzero numerators lie in the disk.
    v = h = old = 0
    n = 0
    for q in range(X + 1, isqrt(2 * X * X) + 1):
        ps = factors[q]
        if prod(ps) != q:
            continue
        n += 1
        u = prod((p * p - 2) ** -2 for p in ps)
        v += 4 ** len(ps) * u
        h += angular(q, 1, ps) * u
        old += angular(q, 1, ps, False) * u
    print(X, n, *(f"{z:.8f}" for z in (v / (v + h), v / (v + old), v * X**3 / log(X) ** 3)))
    return v, h


if __name__ == "__main__":
    fs = prime_factors(150_000)
    direct_tests(fs)
    mixture()
    local_checks()
    print(
        "X, number of denominators, vertical share, share with printed formula, scaled vertical half"
    )
    for X in (10, 100, 1000, 10000, 100000):
        window(X, fs)
