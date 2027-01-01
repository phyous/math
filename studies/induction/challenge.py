"""Independent checks for the induction estimate.

One test uses the full velocity-gradient quadratic form in a moving frame.
Another integrates the weighted cancellation in the original coordinates.
"""

from fractions import Fraction as Q
from math import cos, fsum, pi, sin


def gram(p, beta, lam, eps):
    # n=e1. D=[s,t^T; w, E] with trace E=-s.
    # Decompose E into trace, traceless symmetric part and skew part.
    # Compare the two (t_i,w_i) blocks by Schur complements.
    A = 1 + eps
    B = beta**2 + (beta - p * lam / 2) ** 2 / eps
    diag = B + A / 2 - (p - 1 - beta) ** 2 - lam * (p - Q(1, 2))
    assert diag > 0 and A - abs(lam) > 0
    det = (B - beta**2) * (A - 1) - (beta - p * lam / 2) ** 2
    assert det == 0
    # A slightly larger cancellation multiplier invalidates the trace block
    # even on D = diag(1,-1/2,-1/2).
    assert diag < Q(1, 1000000) * (p - Q(1, 2))

    # Normalize (p-1)J + K = 1. Maximize J^3 (A K + B J)^4.
    d = A * (p - 1) - B
    j = 3 * A / (7 * d)
    assert 0 < j < 1 / (p - 1)
    value = j**3 * (A - d * j) ** 4
    assert value == (3**3 * 4**4 * A**7) / (7**7 * d**3)
    # Rational bound pi > 3.1415926 is sufficient here.
    gn = Q(2**14, 3**12) / Q("3.1415926") ** 2
    cp = p * (p / 2) ** 6 * gn * value * Q(7**7, 8**8)
    if p == 2:
        assert cp * Q("4.42179") ** 8 < 1
    else:
        assert cp < Q(".000732") * (p - 3)
    print("p,trace slack, upper coefficient", float(p), float(diag), float(cp))


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def integrals(p, count):
    # Periodic, nonsingular test field satisfying divergence = 0.
    # D_ij=partial_j b_i. No projection or tensor rotation is used.
    trig = [(cos(2 * pi * i / count), sin(2 * pi * i / count)) for i in range(count)]
    first = []
    second = []
    for x, s in trig:
        for y, t in trig:
            for z, u in trig:
                b = (4 + t + z, s + 0.35 * z, y + 0.4 * x)
                D = ((0, y, -u), (x, 0, -0.35 * u), (-0.4 * s, -t, 0))
                b2 = dot(b, b)
                left = 2 * (x * y + 0.4 * s * u + 0.35 * t * u)
                v = tuple(dot(r, b) for r in D)
                right = dot(b, tuple(dot(r, v) for r in D)) / b2
                weight = b2 ** ((p - 2) / 2)
                first.append(weight * left)
                second.append((p - 2) * weight * right)
    a = fsum(first) / count**3
    c = fsum(second) / count**3
    return a, c


if __name__ == "__main__":
    for row in [
        ("2", ".15767185", ".02486", ".10370"),
        ("3.47", ".92541494", ".07645", ".68933"),
    ]:
        gram(*map(Q, row))
    for p in (2.4, 3.47, 4.25):
        a, c = integrals(p, 36)
        print("p and integrated terms", p, a, c)
        assert abs(a) > 0.0001 and abs(a + c) < 5e-13
