"""Independent stress calibration for the Gaussian curl-one field.
Only standard Python is needed. No flow is simulated.
"""

from decimal import Decimal as D
from decimal import localcontext
from fractions import Fraction as F
from itertools import pairwise, product
from math import comb, exp, fsum, prod, sqrt


def odd(n):
    return prod(range(1, n + 1, 2))


def monomial(powers):
    if any(n % 2 for n in powers):
        return F()
    return F(prod(odd(n - 1) for n in powers), odd(1 + sum(powers)))


# Real and imaginary terms after factoring out sqrt(15/pi)(1+i√7 x)/8
# Each term is (coefficient, exponents of x,y,z).
a = (((1, 2, 0, 0), (-1, 0, 0, 0)), ((1, 1, 1, 0),), ((1, 1, 0, 1),))
b = ((), ((-1, 0, 0, 1),), ((1, 0, 1, 0),))


def component(u, v):
    def term(m, n):
        powers = [j + k for j, k in zip(m[1:], n[1:], strict=True)]
        with_x2 = [powers[0] + 2, *powers[1:]]
        return m[0] * n[0] * F(15, 16) * (monomial(powers) + 7 * monomial(with_x2))

    return sum((term(m, n) for m, n in product(u, v)), F())


for i, j in product(range(3), repeat=2):
    assert component(a[i], a[j]) + component(b[i], b[j]) == int(i == j)
    assert component(b[i], a[j]) - component(a[i], b[j]) == 0

# Polynomial conditional average at rational dot products t. Nine points
# suffice for an identity of degree at most eight (here even four suffice
# with parity). Integrate x and the circle variable as independent moments.
coeff = {0: F(15, 8), 2: F(90, 8), 4: F(-105, 8)}


def spectral_pair(t):
    total = F()
    for i, ci in coeff.items():
        for j, cj in coeff.items():
            for r in range(0, j + 1, 2):
                z = (
                    comb(j, r)
                    * t ** (j - r)
                    * (1 - t * t) ** (r // 2)
                    * F(comb(r, r // 2), 2**r)
                )
                moment = sum(
                    F((-1) ** l * comb(r // 2, l), 1 + i + j - r + 2 * l)
                    for l in range(r // 2 + 1)
                )
                total += ci * cj * z * moment
    return total


def fourth(t):
    return (35 * t**4 - 30 * t**2 + 3) / 8


for j in range(-8, 9):
    t = F(j, 8)
    assert spectral_pair(t) == 9 + fourth(t)
print("Identity covariance and 17 angular moments pass")


# Assemble (9+P4(1-y))(1-y/2)^2 from independent moments using
# a finite-difference interpolation on y=0,1,...,6.
def polynomial():
    d = [spectral_pair(F(1 - i)) * (1 - F(i, 2)) ** 2 for i in range(7)]
    s = [F()] * 7
    basis = [F(1)]
    for j in range(7):
        for i, v in enumerate(basis):
            s[i] += v * d[0]
        d = [y - x for x, y in pairwise(d)]
        basis = [
            (b1 - j * a1) / (j + 1)
            for a1, b1 in zip(basis + [F()], [F()] + basis, strict=True)
        ]
    return s


weights = polynomial()
assert weights[0] == 10
assert sum(c * 2 ** (i + 1) / (i + 1) for i, c in enumerate(weights)) == 6


def variance(r):
    if not r:
        return 6.0
    with localcontext() as ctx:
        ctx.prec = 70
        z = D(2) * D(r) ** 2
        tail = (-2 * z).exp()
        moments = [(1 - tail) / z]
        for j in range(1, len(weights)):
            moments.append((j * moments[-1] - D(2**j) * tail) / z)
        return float(
            sum(
                D(a.numerator) / a.denominator * m
                for a, m in zip(weights, moments, strict=True)
            )
        )


def integrate(r):
    # Compare independent Simpson quadrature after a change to the
    # exponential decay length. Terms after 60 lengths are negligible.
    z = 2 * r * r
    m = max(1, z)
    n = 12000
    h = min(60, 2 * m) / n

    def integrand(j):
        t = 1 - j * h / m
        return (9 + fourth(t)) * ((1 + t) / 2) ** 2 * exp(-z * j * h / m) / m

    return (
        h
        / 3
        * fsum(
            (1 if j in (0, n) else 4 if j % 2 else 2) * integrand(j)
            for j in range(n + 1)
        )
    )


print("radius | standard deviation | radius times standard deviation")
last = -1
for r in (0, 0.125, 0.25, 0.5, 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024):
    answer = variance(r)
    assert abs(integrate(r) / answer - 1) < 1e-9
    scaled = r * sqrt(answer)
    assert last < scaled < sqrt(5)
    last = scaled
    print(f"{r:g} {sqrt(answer):.11g} {scaled:.11g}")
assert sqrt(5) - last < 2e-6
