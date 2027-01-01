"""Independent signed-flux audit using exact Fourier triads and numerical
lifetime quadrature. The latter checks the constants, not an enclosure.
"""

from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import exp, factorial, log, pi, prod, sqrt
from random import Random


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def neg(a):
    return tuple(-x for x in a)


def cross(a, b):
    return tuple(a[i - 2] * b[i - 1] - a[i - 1] * b[i - 2] for i in range(3))


@lru_cache(None)
def sphere(v, j, I):
    # Average of (n.v)^j n_i n_l n_m by enumerating all exponents.
    total = Q(0)
    for a in range(j + 1):
        for b in range(j - a + 1):
            exps = (a, b, j - a - b)
            d = [l + I.count(k) for k, l in enumerate(exps)]
            if any(x % 2 for x in d):
                continue
            term = factorial(j) // prod(factorial(x) for x in exps)
            term *= prod(x**l for x, l in zip(v, exps))
            total += term * Q(
                prod(prod(range(1, x, 2)) for x in d), prod(range(1, sum(d) + 2, 2))
            )
    return total


def triad(seed):
    # Imaginary Fourier coefficients i V(k), pressure orthogonal to V(k).
    rng = Random(seed)
    V = {}
    for k in ((1, 0, 0), (0, 1, 1), (1, 1, 1), (1, -1, -1), (0, 0, 1), (1, 0, 1)):
        V[k] = cross(k, [rng.randrange(-5, 6) for _ in k])
        V[neg(k)] = neg(V[k])
    T = {k: 0 for k in V}
    L = {k: {} for k in V}
    for p, q in product(V, repeat=2):
        k = tuple(a + b for a, b in zip(p, q))
        if k not in V:
            continue
        T[k] += 2 * dot(V[p], q) * dot(V[q], V[k])
        c = neg(k)
        for i, j, l in product(range(3), repeat=3):
            label = tuple(sorted((i, j, l)))
            for f in (p, q, c):
                L[f][label] = L[f].get(label, 0) + 2 * V[p][i] * V[q][j] * V[c][l]
    assert sum(T.values()) == 0 and any(T.values())
    matches = 0
    for n in range(8):
        # (-1)^n (2n+1)! times coefficient of r^(2n+1).
        a = sum(c * sphere(k, 2 * n + 1, I) for k, t in L.items() for I, c in t.items())
        b = sum(t * dot(k, k) ** n for k, t in T.items())
        assert a == Q(6 * b, (2 * n + 3) * (2 * n + 5))
        matches += bool(a)
    return matches


def lifetime():
    A = 7 / 16
    C = 1 / sqrt(15 * pi)
    B = 0.00882
    assert 3 * C < A and 1 / (64 * sqrt(pi)) < B
    S = 2 ** (2 / 3) / (sqrt(3) * pi ** (2 / 3))
    G = (3 * sqrt(3) / (16 * sqrt(pi))) ** (1 / 3)
    assert S * G < 0.25 and 2 / 15 - sqrt(313) / 512 > 0.0369 * 16 / 6
    rng = Random(972)
    for _ in range(25000):
        y = rng.random() ** 5
        X, Y = 1 - y, y / 16
        z = rng.random()
        b, d = sqrt(z), sqrt(1 - z) / 4
        assert (
            C * (3 * X + 32 * Y) * X**0.25 * b**0.5
            + 16 * S * G * X**0.5 * Y**0.75 * d**0.5
            <= A
        )
        assert 16 * (G**3 / (3 * sqrt(3))) * Y**0.75 * d**1.5 <= B

    def integrate(x):
        a = log(16 * A / B**3 * x**3 / (1 + 3 * x) ** 2)
        delta = (64 - a) / 20000
        h = j = 0.0
        for i in range(20000):
            e = exp(a + (i + 0.5) * delta)
            lo = 0.0
            hi = max(e**0.5, e**0.75)
            for _ in range(45):
                z = (lo + hi) / 2
                if -4 * z**3 + A * e**1.25 + 3 * B * e**0.75 * z * z > 0:
                    lo = z
                else:
                    hi = z
            m = 2 * z * (A * e**1.25 + B * e**0.75 * z * z - z**3)
            h += delta * e / m
            j += 0.0369 * delta * e * e / m
        assert (
            abs(
                h / (B**2 / A**2 * (0.25 / x**2 + 1 / (3 * x) - log(1 + 3 / x) / 9)) - 1
            )
            < 5e-7
        )
        assert (
            abs(
                j
                / (
                    24
                    * 0.0369
                    / (A * B)
                    * (log((x + 3) / (x + 1 / 3)) / 32 + 1 / (12 * (1 + 3 * x)))
                )
                - 1
            )
            < 5e-7
        )
        return h, j

    hi, mid, lo = [integrate(x) for x in (0.0102, 0.0101, 0.0072)]
    print("Lifetime and cost", hi, mid, lo)
    assert hi[0] < 1 < mid[0] and hi[1] > 34 and lo[0] < 2 and lo[1] - mid[1] > 0.21


if __name__ == "__main__":
    print("Nonzero matched Fourier moments", sum(triad(i) for i in range(15)))
    lifetime()


def mellin_magnitudes():
    """Independently compare the radial kernel against the modulus in (23).
    Trapezoidal quadrature on log radius is a floating point diagnostic.
    """
    from cmath import exp as cexp
    from math import cos, sin, tanh

    def kernel(w):
        q = exp(w)
        if q < 2:
            # Taylor recurrence for 1 - E cos(q X) on the six-sphere
            y = 1.0
            s = 0.0
            for n in range(1, 18):
                y *= -q * q / (2 * n * (2 * n + 5))
                s -= y
        else:
            s = 1 - 15 * ((3 - q * q) * sin(q) - 3 * q * cos(q)) / q**5
        return (2 / 5) * s / q

    step = 1 / 1024
    samples = [
        (n * step, step * kernel(n * step)) for n in range(-36 * 1024, 36 * 1024)
    ]
    for t in (0, 0.1, 1, 2, 4, 8, 16, 32, 64):
        value = sum(kw * cexp(-1j * t * w) for w, kw in samples)
        factor = tanh(pi * t / 2) / t if t else pi / 2
        theory = sqrt(18 * pi * factor / prod(d * d + t * t for d in [1, 2, 4, 6]))
        print("Mellin amplitude", t, abs(value), theory)
        assert abs(abs(value) / theory - 1) < 1e-5
        if t == 0:
            assert abs(value - pi / 16) < 1e-10


mellin_magnitudes()
