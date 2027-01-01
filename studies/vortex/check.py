"""Independent moment and control checks. Run with python3 check.py."""

from math import exp, log, fsum, isclose
from itertools import product
from random import Random


def formulas(b, node=True):
    # At b = exp(time) the conditional contribution on axis is
    # b exp(-s) (1-s) for a sign-changing column, b exp(-s) otherwise.
    if not node:
        return 1.0, 1.0, b * b / (2 * b - 1)
    return (
        1 / b,
        (1 + 2 * (b - 1) * exp(-b / (b - 1))) / b,
        b**2 * (2 * b**2 - 2 * b + 1) / (2 * b - 1) ** 3,
    )


def radial_integral(b, node):
    # Integrate against the exponential law in squared radius.
    # Split both at the sign change and at the point the density has
    # attenuated by exp(-20). Refine on the early part for b close to 1.
    scale = (b - 1) / b
    stops = sorted(set((0.0, 1.0, min(20 * scale, 64.0), 64.0)))
    n = 4096
    accum = [[] for i in range(3)]
    for x0, x1 in zip(stops, stops[1:]):
        for j in range(n + 1):
            x = x0 + (x1 - x0) * j / n
            mult = 1 if j in (0, n) else 4 if j % 2 else 2
            factor = (x1 - x0) * mult / (3 * n * scale) * exp(-x / scale)
            p = 1 - x if node else 1.0
            for i, y in enumerate((p, abs(p), b * p * p * exp(-x))):
                accum[i].append(y * factor)
    return tuple(map(fsum, accum))


def pde(t, node):
    # E Z² is a radial parabolic solution exp(-c s) * (d0 + d1 s + d2 s²).
    # Use the moment equation, without the Gaussian endpoint law.
    def rhs(w):
        c, d0, d1, d2 = w
        return [
            c - c * c,
            (2 - c) * d0 + d1,
            (3 - 3 * c) * d1 + 4 * d2,
            (4 - 5 * c) * d2,
        ]

    def add(w, k, h):
        return [x + h * y for x, y in zip(w, k)]

    n = 4096
    h = t / n
    w = [2.0, 1.0, -2.0 if node else 0.0, 1.0 if node else 0.0]
    for _ in range(n):
        a = rhs(w)
        b = rhs(add(w, a, h / 2))
        c = rhs(add(w, b, h / 2))
        d = rhs(add(w, c, h))
        w = [
            x + h * (j + 2 * k + 2 * u + v) / 6 for x, j, k, u, v in zip(w, a, b, c, d)
        ]
    return w[1]


def trig_test():
    # Unit-amplitude ABC solution. At quarter-period grid positions all
    # gradients and velocities are integral. i,j,k name coordinate angles.
    s = (0, 1, 0, -1)
    c = (1, 0, -1, 0)

    def point(i, j, k):
        w = (s[k] + c[j], s[i] + c[k], s[j] + c[i])
        a = ((0, -s[j], c[k]), (c[i], 0, -s[k]), (-s[i], c[j], 0))
        return w, a

    cube = list(product(range(4), repeat=3))
    nonzero = 0
    for x in cube:
        w, a = point(*x)
        _, opposite = point(*((i + 2) % 4 for i in x))
        assert all(a[i][j] == -opposite[i][j] for i, j in product(range(3), repeat=2))
        assert tuple(a[i - 1][i - 2] - a[i - 2][i - 1] for i in range(3)) == w
        stretch = [sum(a[i][j] * w[j] for j in range(3)) for i in range(3)]
        grad_energy = [sum(a[i][j] * w[i] for i in range(3)) for j in range(3)]
        assert stretch == grad_energy
        nonzero += any(stretch)
    assert nonzero > 24
    # Full gradient second moments, including all 72 mixed pairs.
    for i, j, k, l in product(range(3), repeat=4):
        cov = sum(point(*x)[1][i][j] * point(*x)[1][k][l] for x in cube)
        assert cov == 32 * int(i == k and j == l and i != j)
    # The impact of assuming the wrong matrix order for two visits.
    r = Random(9881)
    failures = 0

    def act(row, a):
        return tuple(sum(row[i] * a[i][j] for i in range(3)) for j in range(3))

    def dot(row, col):
        return sum(i * j for i, j in zip(row, col))

    for _ in range(500):
        ell = [r.randrange(-3, 4) for _ in range(3)]
        _, a = point(*r.choice(cube))
        _, b = point(*r.choice(cube))
        omega, _ = point(*r.choice(cube))
        true = dot(act(act(ell, a), b), omega)
        reverse = dot(act(act(ell, b), a), omega)
        failures += true != reverse
    assert failures > 200
    print("Gradient covariance entries checked", 81, "nonzero stretches", nonzero)
    print("Reversed-order disagreements among 500 products", failures)


def check():
    trig_test()
    errors = [0.0] * 4
    table = []
    for j in range(1, 25):
        b = 2 ** (j / 4)
        for node in (True, False):
            exact = formulas(b, node)
            num = radial_integral(b, node)
            for i in range(3):
                errors[i] = max(errors[i], abs(num[i] / exact[i] - 1))
            f = pde(log(b), node)
            errors[3] = max(errors[3], abs(f / exact[2] - 1))
            m, a, e = exact
            vbest = (a / m) ** 2 - 1
            vord = e / m**2 - 1
            assert 0 <= vbest < vord
            if node:
                assert vbest > 0
                table.append((b, vord, vbest))
            else:
                assert vbest == 0
    print("Maximum relative discrepancies, mean, absolute, square, PDE", errors)
    assert max(errors) < 2e-7
    print("stretch,ordinary,best")
    for row in table:
        print(",".join(f"{v:.10g}" for v in row))


if __name__ == "__main__":
    check()
