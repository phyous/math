"""Rational-arithmetic check of the finite constants, given (3) or (30).

Run with python3 check.py. Only printed decimals use binary floating point.
No numerical quadrature, machine exponentials or mpmath are needed.
"""

from fractions import Fraction as F
from functools import lru_cache
from math import isqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

GRID = 10**18
P0 = F(".45")
Q0 = F(".30")
RATE = F(12, 7)
SLOPE = F(".063")
SHARP_SLOPE = F(".074")
TOTAL_COEFFICIENT = F(1)
TV70 = F(".00608")
TV66 = F(".003785")


def floor(x):
    return F(int(x * GRID), GRID)


def up(x):
    return floor(x) + F(1, GRID)


@lru_cache(None)
def exp(x):
    """Lower/upper via Taylor, bounding subsequent ratios by 1/2."""
    x = F(x)
    assert -20 <= x <= 20
    if x < 0:
        l, h = exp(-x)
        return 1 / h, 1 / l
    t = s = F(1)
    for j in range(1, 101):
        t *= x / j
        s += t
    return floor(s), up(s + t)


def root_hi(x, n):
    lo = 0
    hi = 2 * GRID
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if F(mid, GRID) ** n > x:
            hi = mid
        else:
            lo = mid
    assert F(lo, GRID) ** n <= x < F(hi, GRID) ** n
    return F(hi, GRID)


def tail(p):
    return p / (2 * (1 - p) ** 2)


def defect(s):
    return 1 - 1 / (1 + s) ** 2


def double(p):
    return p * tail(p)

def criterion(n, b, k, p, q):
    x = n * k
    assert x >= F("4.41"), "minimum separation condition"
    assert p < P0 * exp(-x)[0], "spatial input fails (7)"
    assert q < Q0 * exp(-RATE * x)[0], "physical input fails (7)"
    return RATE * x / b


def constants():
    z, w = F(".0122"), F(".000521")
    d, e = F(".043"), F(".284")
    a = F("4.41")
    for f, c in [(1, z), (RATE, w), (F(5, 7), d), (F(2, 7), e)]:
        assert exp(-a * f)[1] < c, "initial exponent"
    # (11)-(12). The denominator factors increase with scale decay.
    u, v, c = F(".913"), F(".723"), F(".43")
    assert 2 * P0 + Q0 * d <= u
    assert double(u * z) < c * z**2
    assert 2 * Q0 + c * e <= v
    assert double(v * w) < Q0 * w**2
    r, hs = F(".2152"), F(".464")
    assert tail(c * z**2) < r * z**2
    assert r < hs**2, "spatial norm comparison"

    def factor(t):
        return t * Q0 + (t + 1) * c * e

    assert factor(2) < F(".967") and tail(factor(2) * w) < w
    assert factor(6) < F("2.655") and factor(6) * w < F(".0014")
    for t, lim in [(3, ".002"), (4, ".0033"), (6, ".007")]:
        assert 2 * (tail(factor(t) * w) / w * d) ** 2 < F(lim), "ground error (15)"

    # (16): both projected moments must choose the same sign.
    j, k = F(".99"), F("1.01")
    assert (1 - r * z**2) * (1 - F(".002") * z**2) > j
    assert (1 + r * z**2) * (1 + F(".002") * z**2) < k
    assert 2 * j > k and 2 * j**2 > k * (k - j)

    # (20)-(24), measuring errors in units of exp(-kappa * length).
    arc = F(".467")
    sqrt_hi = 1 + r * z**2 / 2
    assert (hs * sqrt_hi + r * z) / (1 - r * z**2) < arc, "whole arc (20)"
    jump = 2 * arc * z**3 + F(".007") + F(".002") * z
    assert jump < F(".0071") and F(".0071") / (1 - z) < F(".0073")
    marg = F(".48")
    assert arc + F(".0033") + F(".0073") < marg
    pair = F(".492")
    assert arc * (1 + z) + 2 * (F(".002") + F(".0073")) < pair
    assert pair / (1 - z) < F(".5")
    assert marg + F(".5") < TOTAL_COEFFICIENT, "total spectral error"
    # (29), with 355/113 as a strict upper bound on pi.
    assert F(280) / F("31.5") * (2 * r / (1 - r * z**2) + F(".002")) * z**2 < F(".00058")
    assert (F(355, 113) ** 2 + F(".00058")) / F(".24") < F("41.13")
    # Section 10. The 132-ring partition bound and the 0.266 gap
    # are inputs from the separate half-turn calculation.
    u = F(".00757")
    assert exp(-F(".074")*66)[1] < u, "decay at 66"
    err = F(264)/F("33.6") * (2*r/(1-r*u**2) + F(".002")) * u**2
    assert err < F(".00020"), "sharper seam"
    energy = F(700741,500000) + F(".216702")/(132*F("10.5"))
    assert energy < F("1.402") and 2*energy/3 < F(".935"), "transverse energy"
    ramp = (F(".935") * F(355,113)**2 + F(".00020"))/F(".266")
    assert ramp < F("34.70") < 35, "local twist over 35 bonds"
    print("Scaled spatial tail, block step, list step", *map(float, [r, jump, pair]))

def spectrum(n, b, k, p, q, tv, ent, shown):
    g = criterion(n, b, k, p, q)
    l, h = exp(-k * n)
    # Both edges of a rounding interval for the exponential bound itself.
    eps = F(1, 200000000)
    assert shown - eps < l <= h < shown + eps, "rounded exponential bound"
    assert TOTAL_COEFFICIENT * h / 2 < tv, "claimed total variation at first cut"
    assert (F(1, 4) + tv)**ent.denominator * 2**ent.numerator < 1
    print("Minimum arc, norm bound, entropy floor", n, float(shown), float(ent))
    return g


def anisotropic(n, b, p0, q0, a, s_max, t_max, p, q, hs, p1, q1, k, gap):
    a, p, q, k, gap = map(F, (a, p, q, k, gap))
    s0, t0 = tail(p0), tail(q0)
    root = root_hi(s0, n) + (exp(a * b)[1] - 1) * root_hi(1 + s0, n)
    s = up(root**n)
    t = t0 * (exp(2 * n * b * a)[1] + exp(-2 * n * b * a)[1]) / 2
    assert s < F(s_max) and t < F(t_max), "single-ion transfer (26)-(27)"
    assert defect(F(s_max)) < p and defect(F(t_max)) < q, "restart inputs"
    print("Radius and relative tails", *map(float, [a, s, t]))

    for limit, window in hs:
        p = up(double(1 - (1 - p) ** 2 * (1 - q)))
        h = 2 * q + 3 * p
        y = F(limit)
        assert 0 < h < y < F(1, 2), "early defect"
        rate = max(gap, F(window))
        low = F(isqrt(int((1 - 2 * y) * GRID**2)), GRID)
        assert low**2 <= 1 - 2 * y
        assert y * exp(b * rate)[1] < 1 - y + low, "early gap (28)"
        print("  n, h, gap floor", n, float(h), float(rate))
        q = up(double(1 - (1 - q) ** 2 * (1 - p)))
        n *= 2
        b *= 2
    assert p < F(p1) and q < F(q1), "restart after windows"
    final = criterion(n, b, k, F(p1), F(q1))
    assert gap < final, "asymptotic gap"
    print("  n, p, q, gap floor", n, *map(float, [p, q, final]))


def main():
    constants()
    base = 70, F("31.5"), F(".00520"), F(".000133")
    sharp = 66, F("33.6"), F(".00338"), F(".0000501")
    for row, rate, tv, ent, shown in [
        (base, SLOPE, TV70, "1.96", ".01215518"),
        (sharp, SHARP_SLOPE, TV66, "1.978", ".00756669"),
    ]:
        n, b, p, q = row
        assert spectrum(n, b, rate, p, q, tv, F(ent), F(shown)) >= F(".24")

    anisotropic(*base, ".0014", ".07520", ".01597", ".135", ".032",
                [(".28138", ".0504"), (".06897", ".0522"), (".003102", ".0513")],
                ".000525", ".00000212", ".012", ".045")
    anisotropic(*sharp, ".0014", ".05158", ".00623", ".096", ".013",
                [(".11225", "0"), (".00897", "0")],
                ".001910", ".00001334", ".0206", ".069")
    anisotropic(*sharp, ".00155", ".07428", ".01212", ".134", ".024",
                [(".24916", "0"), (".05313", "0"), (".001828", "0")],
                ".000335", ".000000673", ".0135", ".045")


if __name__ == "__main__":
    main()
