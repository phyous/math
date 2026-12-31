# /// script
# requires-python = ">=3.12"
# dependencies = ["mpmath>=1.3,<2"]
# ///
"""Independent direct-lattice, Fourier, Hecke, and Euler-factor checks."""

from fractions import Fraction as F
from functools import lru_cache
from math import factorial

import mpmath as mp

mp.mp.dps = 64


@lru_cache(None)
def xi(n):
    return mp.pi ** (-mp.mpf(n) / 2) * mp.gamma(mp.mpf(n) / 2) * mp.zeta(n)


def scattering(k):
    return xi(2 * k - 1) / xi(2 * k)


@lru_cache(None)
def sigma(k, n):
    return sum(mp.mpf(i) ** (1 - 2 * k) for i in range(1, n + 1) if n % i == 0)


@lru_cache(None)
def fourier(k, z):
    x, y = z.real, z.imag
    f = y**k + scattering(k) * y ** (1 - k)
    fx = mp.mpf(0)
    fy = k * y ** (k - 1) + (1 - k) * scattering(k) * y ** (-k)
    for n in range(1, 2 + int(190 / (2 * mp.pi * y))):
        w = 2 * mp.pi * n
        terms = [
            mp.mpf(factorial(k - 1 + j)) / (factorial(j) * factorial(k - 1 - j) * (2 * w * y) ** j)
            for j in range(k)
        ]
        a = 2 * mp.exp(-w * y) * n ** (k - 1) * sigma(k, n) / xi(2 * k)
        f += a * sum(terms) * mp.cos(w * x)
        fx -= a * w * sum(terms) * mp.sin(w * x)
        fy -= a * mp.cos(w * x) * sum((w + j / y) * v for j, v in enumerate(terms))
    return f, fx, fy


def direct(k, z, radius):
    x, y = float(z.real), float(z.imag)
    f = fx = fy = 0.0
    for m in range(-radius, radius + 1):
        for n in range(-radius, radius + 1):
            if not (m or n):
                continue
            a = m * x + n
            d = a * a + (m * y) ** 2
            t = (y / d) ** k
            f += t
            fx -= 2 * k * t * m * a / d
            fy += k * t * (1 / y - 2 * m * m * y / d)
    return [v / (2 * float(mp.zeta(2 * k))) for v in (f, fx, fy)]


def raw(z):
    a, ax, ay = fourier(6, z)
    b, bx, by = fourier(3, z)
    return a * b + z.imag**2 * (ax * by - ay * bx) / 18


def cells(n, z):
    for d in range(1, n + 1):
        if n % d == 0:
            for b in range(d):
                yield ((n // d) * z + b) / d


def avg(n, fun, z):
    vals = [fun(w) for w in cells(n, z)]
    return sum(vals) / len(vals)


def tau(k):
    return (mp.mpf(2) ** k + mp.mpf(2) ** (1 - k)) / 3


def factor(t):
    return (1 - t / tau(4)) * (1 - t / tau(9))


def filtered(z):
    b = avg(2, raw, z)
    c = avg(2, lambda v: avg(2, raw, v), z)
    return raw(z) - (1 / tau(4) + 1 / tau(9)) * b + c / (tau(4) * tau(9))


def euler():
    # Formal power series, rational and exact.
    for a in (F(0), F(1), F(7, 6), F(-5, 4), F(31, 13)):
        coeff = [F(1), a]
        for _ in range(30):
            coeff.append(a * coeff[-1] - coeff[-2])
        for p in (2, 3, 5):
            x = F(1, p**5)

            def conv(k, coeff=coeff, x=x):
                return sum(coeff[j] * coeff[k - j] * x**j for j in range(k + 1))

            for k, v in enumerate(coeff):
                assert v * sum(x**j for j in range(k + 1)) == conv(k) - x * conv(k - 2)


def run():
    euler()
    z = mp.mpc("0.257", "1.14")
    for k in (3, 6):
        f = fourier(k, z)
        g = direct(k, z, 150)
        error = max(abs(a - b) for a, b in zip(f, g))
        print(f"k={k} maximum lattice-vs-Fourier value/derivative difference {float(error):.3g}")
        assert error < mp.mpf("3e-8")
        assert abs(avg(2, lambda w, k=k: fourier(k, w)[0], z) - tau(k) * f[0]) < mp.mpf("1e-45")
    f = filtered(z)
    mirror = filtered(-z.conjugate())
    assert abs(f - filtered(-1 / z)) < mp.mpf("1e-40")
    assert abs(f - filtered(z + 1)) < mp.mpf("1e-40")
    print("even, odd parts", mp.nstr((f + mirror) / 2, 12), mp.nstr((f - mirror) / 2, 12))
    assert abs(f - mirror) > mp.mpf("1e-8")
    assert abs(f + mirror) > mp.mpf("1e-8")
    assert abs(fourier(6, mp.mpc(0, "1.2"))[1]) < mp.mpf("1e-50")
    # T_2 squared is (7 T_4 + 2 I)/9 under probability normalization.
    lhs = avg(2, lambda w: avg(2, raw, w), z)
    rhs = (7 * avg(4, raw, z) + 2 * raw(z)) / 9
    assert abs(lhs - rhs) < mp.mpf("1e-45")
    pred = scattering(6) * factor(tau(-2))
    for y in (10, 100, 1000):
        w = mp.mpc(0, y)
        scaled = y * y * filtered(w)
        print(f"y={y}, scaled signal {float(scaled):.9f}, expected limit {float(pred):.9f}")
        # Compare to power terms after exact annihilation of the two large terms.
        correction = scattering(3) * scattering(6) * factor(tau(-7)) * mp.mpf(y) ** (-5)
        assert abs(scaled - pred - correction) < mp.mpf("1e-4")
    print("Euler coefficients, modular invariance, Hecke composition and cusp tails passed")


if __name__ == "__main__":
    run()
