"""Independent numerical checks on the time representation, not an orbit solver.

Run with Python 3.10 or later. All assertions use ordinary floating point.
"""

import itertools
from math import cos, fsum, pi, sin, sqrt


def nodes(n):
    # Gauss-Legendre on [-1,1] for probability measure dx/2.
    for j in range(1, n + 1):
        x = cos(pi * (j - 0.25) / (n + 0.5))
        for _ in range(20):
            a, b = 1.0, x
            for i in range(2, n + 1):
                a, b = b, ((2 * i - 1) * x * b - (i - 1) * a) / i
            derivative = n * (a - x * b) / (1 - x * x)
            if abs(b / derivative) < 2e-16:
                break
            x -= b / derivative
        else:
            raise AssertionError("quadrature did not converge")
        yield x, 1 / ((1 - x * x) * derivative**2)


def spectral(kappa, n):
    # Nystrom discretization, direct sinc, power iteration with residual test.
    x, w = zip(*nodes(n))
    assert abs(fsum(w) - 1) < 1e-13
    c = pi * kappa / 2
    op = [
        [
            kappa
            * sqrt(w[i] * w[j])
            * (sin(c * (t - s)) / (c * (t - s)) if i != j else 1)
            for j, s in enumerate(x)
        ]
        for i, t in enumerate(x)
    ]
    v = [sqrt(t) for t in w]
    for _ in range(60):
        z = [fsum(a * b for a, b in zip(row, v)) for row in op]
        norm = sqrt(fsum(a * a for a in z))
        if max(abs(a / norm - b) for a, b in zip(z, v)) < 1e-14:
            assert min(v) > 0
            return norm
        v = [a / norm for a in z]
    raise AssertionError("power iteration did not converge")


def difference(n, k, rho):
    # Central chord energy. Construct the two amplitudes from the time laws
    # alone. This uses no derivative formula and no conditional expectation.
    mass, energy = [], []
    profiles = []
    base = [2 * sin(pi * i / n) ** 2 for i in range(n + 1)]
    for sign in (-1, 1):
        w = [b * (1 + sign * rho * cos(2 * pi * k * i / n)) for i, b in enumerate(base)]
        w[-1] = 0
        profiles.append(w)
        mass.append(fsum(w) / n)
        u = [sqrt(v) for v in w]
        energy.append(n * fsum((a - b) ** 2 for a, b in itertools.pairwise(u)))
    assert max(abs(v - 1) for v in mass) < 1e-13
    assert max(abs((a + b) / 2 - f) for a, b, f in zip(*profiles, base)) < 1e-14
    return fsum(energy) / (2 * pi**2)


def main():
    table = [
        (0.1, 0.099726534),
        (0.25, 0.245783041),
        (0.5, 0.467791059),
        (0.75, 0.649105423),
        (1.0, 0.783368789),
    ]
    for kappa, target in table:
        v, w = [spectral(kappa, n) for n in (20, 41)]
        assert abs(v - w) < 1e-13 and abs(v - target) < 5.01e-10
        print("band", kappa, "probability", round(v, 12))
    trials = 0
    for k in (2, 3, 7, 16, 37):
        for rho in (0, 0.02, 0.28, 0.6, 0.8, 0.96, 0.99):
            wanted = 1 + k * k * (1 - sqrt(1 - rho * rho))
            n = 256 * k
            a, b, c = (difference(n * j, k, rho) for j in [1, 2, 4])
            # Each Dirichlet energy converges quadratically from below.
            assert 0 < a < b < c < wanted and abs((b - a) / (c - b) - 4) < 0.05
            extrapolated = (4 * c - b) / 3
            assert abs(extrapolated / wanted - 1) < 1e-7
            trials += 1
    print(trials, "two-orbit tests passed, with three grid sizes per test")


if __name__ == "__main__":
    main()
