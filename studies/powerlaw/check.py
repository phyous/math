"""Exact checks of two-cut filtering, spectral intertwining and the fixed-field example."""

from fractions import Fraction as F
from itertools import product

LAMBDA = F(337, 625)
SHIFTED_GAP_COEFFICIENT = 2


def inner(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def mv(A, x):
    return [inner(row, x) for row in A]


def mm(A, B):
    return [[inner(row, col) for col in zip(*B)] for row in A]


def add(*matrices):
    return [[sum(c) for c in zip(*rows)] for rows in zip(*matrices)]


def eye_minus(A):
    return [[int(i == j) - x for j, x in enumerate(r)] for i, r in enumerate(A)]


def at_cut():
    # Two sites per column, each with two binary subsystems. All untouched
    # bond pairs are in their unique pure ground state. Keep the four
    # binary subsystems affected by one reconnection on two sheets.
    basis = list(product(range(2), repeat=4))
    coeff = [F(3, 5), F(4, 5)]

    def projector(i, j):
        def entry(u, v):
            if any(u[k] != v[k] for k in range(4) if k not in (i, j)):
                return 0
            if u[i] != u[j] or v[i] != v[j]:
                return 0
            return coeff[u[i]] * coeff[v[i]]

        return [[entry(u, v) for v in basis] for u in basis]

    def sectors(pairing):
        P, Q = [projector(*p) for p in pairing]
        R, S = eye_minus(P), eye_minus(Q)
        vacuum = [
            coeff[u[i]] * coeff[u[k]] if u[i] == u[j] and u[k] == u[l] else F(0)
            for u in basis
            for (i, j), (k, l) in [pairing]
        ]
        return [mm(P, Q), add(mm(P, S), mm(R, Q)), mm(R, S)], vacuum

    D, psi = sectors(((0, 1), (2, 3)))
    E, phi = sectors(((0, 3), (2, 1)))
    assert inner(psi, phi) == LAMBDA, "reconnected vacuum overlap"
    A = add(*(mm(E[i], D[i]) for i in range(3)))
    assert mm(E[0], D[0]) != mm(D[0], E[0])
    assert mv(A, psi) == [LAMBDA * x for x in phi], "forward spectral filter"
    assert mv(list(zip(*A)), phi) == [LAMBDA * x for x in psi], "reverse spectral filter"
    weights = [inner(psi, mv(P, psi)) for P in E]
    assert sum(weights) == 1 and min(weights) >= 0
    two_cut = sum(
        weights[i] * weights[j]
        for i, j in product(range(3), repeat=2)
        if i + j == 0
    )
    # The reduced interval carries exactly the two exposed virtual spins.
    eigenvalues = [x**2 * y**2 for x, y in product(coeff, repeat=2)]
    assert two_cut == inner(eigenvalues, eigenvalues) ** 2, "two-cut projection"
    print("vacuum overlap", LAMBDA, "surviving two-cut weight", two_cut)


def tails(m, p):
    # After explicitly summing part of the tail use lower/upper rectangles.
    cut = m + 12
    partial = sum(F(1, r**p) for r in range(m, cut))
    return [
        partial + F(1, (p - 1) * k ** (p - 1))
        for k in (cut, cut - 1)
    ]


def test_words(n):
    # Enclose the full onsite sums independently of the ring cutoff.
    c, d = tails(1, 2), tails(1, 3)
    m = (n + 1) // 2
    field = F(1, 2)
    words = list(product(range(3), repeat=n))
    states = set()
    for word in words:
        u, v = word.count(1), word.count(2)
        pairs = tuple(
            sum(word[i] == word[(i + r) % n] == c for i in range(n))
            for c in (1, 2)
            for r in range(1, m)
        )
        states.add((u, v, pairs))
    shifted = []
    for u, v, pairs in states:
        if u == n or v == n:
            continue
        interaction = sum(
            F(pairs[r - 1] + pairs[m + r - 2], r**2)
            + F(pairs[m + r - 2], r**3)
            for r in range(1, m)
        )
        lower = (u + v) * c[0] + v * d[0] - interaction
        if u + v > 0:
            assert lower >= 1, "nonconstant clean cost"
        shifted.append(lower - field * (u + v))
    # Bounds for the two constant nonzero words.
    e1 = [n * (x - sum(F(1, r**2) for r in range(1, m))) for x in c]
    assert e1[0] >= 1
    e2_upper = e1[1] + n * (d[1] - sum(F(1, r**3) for r in range(1, m)))
    assert e2_upper - n * field < min(shifted), "fixed-field leading pair"
    lo, hi = tails(m, 3)
    assert 0 < n * lo < n * hi < 1
    print(n, len(words), "words, shifted gap in", float(n * lo), float(n * hi))


def limit_test():
    limits = []
    for n in (2047, 2048, 4095, 4096):
        m = (n + 1) // 2
        limits.extend(n * n * z for z in tails(m, 3))
    assert max(abs(x - SHIFTED_GAP_COEFFICIENT) for x in limits) < F(1, 200), (
        "scaled splitting bracket"
    )
    print("L times splitting, enclosure for four sample lengths", float(min(limits)), float(max(limits)))


if __name__ == "__main__":
    at_cut()
    for n in range(8, 11):
        test_words(n)
    limit_test()
