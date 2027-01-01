"""Independent checks for the Galerkin observation problem.

Verify the invariant family by exact convolution of sine modes, including the
discarded pair. Compare derivative recursion and time integrals in two bases.
Check Lagrange weights and remainder on nonuniform time stencils.
"""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import pairwise, product
from math import factorial

if not __debug__:
    raise RuntimeError("Assertions must be enabled")


def transfer(a, b, c, cut):
    # Streamwise shear a sin(y) times the x derivative of
    # b sin(x)+c cos(x)sin(y). Its four positive and negative
    # frequency pairs in the last term use signed-sine coordinates.
    # sin(k⋅x) cos(l⋅x) contributes equally to k+l and k-l.
    source = {(0, 1): a}
    target = {(1, 0): b, (1, 1): c / 2, (1, -1): -c / 2}
    out = defaultdict(Q)
    for (i, j), A in source.items():
        for (x, y), B in target.items():
            for s in [-1, 1]:
                u, v = i + s * x, j + s * y
                if u * u + v * v > cut * cut:
                    continue
                out[abs(u), v if u > 0 else -v] += (1 if u > 0 else -1) * A * B * x / 2
    return {k: t for k, t in out.items() if t}


def family():
    for a, b, c in product(map(Q, [-3, -1, 1, 2]), repeat=3):
        keep = {(1, 0): -a * c / 2, (1, 1): a * b / 2, (1, -1): -a * b / 2}
        assert transfer(a, b, c, 2) == keep
        tail = {(1, 2): a * c / 4, (1, -2): a * c / 4}
        assert transfer(a, b, c, 3) == {**keep, **tail}
        assert b * keep[1, 0] + c * (keep[1, 1] - keep[1, -1]) / 2 == 0
    print("64 shear choices, exact transport and nonlinear energy cancellation")


def series(n=60):
    # Unscaled Taylor recursion and elimination b'=-exp(-2t) integral(b)/2.
    # The resulting entire function solves b''+2b'+exp(-2t)b/2=0.
    expo = lambda a, j: Q(a**j, factorial(j))
    b, c, d = [Q(1)], [Q(0)], [Q(1), Q(0)]

    def con(a, coeff, j):
        return sum(expo(a, j - h) * coeff[h] for h in range(j + 1))

    for j in range(n):
        b.append((-b[j] + con(-1, c, j) / 2) / (j + 1))
        c.append((-2 * c[j] - con(-1, b, j)) / (j + 1))
        d.append((-2 * (j + 1) * d[j + 1] - con(-2, d, j) / 2) / ((j + 2) * (j + 1)))
        assert d[j + 1] == con(1, b, j + 1)
        assert con(2, c, j + 1) == -d[j] / (j + 1)
    # Leading integral coefficient, normalized by the cell volume.
    energy = [
        sum(c[j] * c[k - j] for j in range(k + 1)) / (4 * (k + 1)) for k in range(n)
    ]
    assert energy[:3] == [0, 0, Q(1, 12)]
    print(n, "orders matched. Leading integrated shell coefficient", energy[2])


def interpolation():
    # Lagrange weight bound for a scalar component, on either adjacent cell.
    # Include evaluation in the interpolation nodes and the extreme extrapolation.
    runs = 0
    for m in range(2, 9):
        from math import prod

        nodes = [Q(i * i, (m - 1) ** 2) for i in range(m)]
        delta = min(y - x for x, y in pairwise(nodes))
        for x in [Q(i, 9) for i in range(-9, 19)]:
            weight = [prod((x - t) / (s - t) for t in nodes if t != s) for s in nodes]
            assert sum(map(abs, weight)) <= (4 / delta) ** (m - 1) / factorial(m - 1)
            # Monic degree m attains the exact product in the remainder.
            err = x**m - sum(w * s**m for w, s in zip(weight, nodes))
            assert err == prod(x - s for s in nodes) and abs(err) <= 2**m
            runs += 1
    print(runs, "interpolation stencils")


if __name__ == "__main__":
    family()
    series()
    interpolation()
