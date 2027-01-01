# /// script
# requires-python = ">=3.12"
# dependencies = ["mpmath==1.4.1"]
# ///
"""Noninteger shape test of the continuous inverse in equations (11)-(12).
The compact polynomial weights have more derivatives than are used here.
"""

from math import comb

import mpmath as mp

mp.mp.dps = 42
p = mp.mpf(7) / 4
A = mp.gamma(p + 2)
c = mp.mpf(3) / 5
change = mp.mpf(1) / 100
one = mp.mpf(1)
half = one / 2


def pieces(s):
    # Scaled Beta(4,4) densities with support lengths s/2.
    # Each has second raw moment mid^2 + (s/2)^2/36.
    m = (5 * s / 4) ** 2 + s * s / 144
    n = (7 * s / 4) ** 2 + s * s / 144
    polynomials = {}
    for j, weight in enumerate((n / (n - m), -m / (n - m))):
        left = s * (1 + j * half)
        right = left + s / 2
        for i in range(4):
            k = 3 + i
            a = weight * 140 * comb(3, i) / (s / 2) ** (k + 1)
            for rho, u in ((left, (-1) ** i * a), (right, a)):
                polynomials[rho, k] = polynomials.get((rho, k), 0) + u
    return polynomials


def check(s):
    terms = pieces(s)
    knots = sorted({r for r, k in terms})

    def power(t, a):
        return sum(
            b * mp.factorial(k) / mp.factorial(k + a) * (t - r) ** (k + a)
            for (r, k), b in terms.items()
            if r < t
        )

    assert abs(power(3 * s, 1) - 1) < mp.mpf("1e-30")
    assert abs(mp.quad(lambda t: t * t * power(t, 0), knots)) < mp.mpf("1e-30")
    # Expand the fractional resolvent against each truncated power.
    form = [
        (r, k - p, b * mp.factorial(k) / A / mp.gamma(k + 1 - p))
        for (r, k), b in terms.items()
    ]

    def inv(t):
        return mp.fsum(
            b * (t - r) ** a * mp.hyp1f1(1, 1 + a, -c * (t - r))
            for r, a, b in form
            if r < t
        )

    mx = 0
    for x in (s * mp.mpf("1.25"), s * mp.mpf("1.8"), one):
        split = [u for u in knots if u < x] + [x]
        main = power(x, 2)
        tail = mp.quad(lambda t, x=x: mp.exp(-c * (x - t)) * power(t, 2), split)
        for dc in (0, change):
            signal = mp.quad(
                lambda t, x=x, dc=dc: (
                    (x - t) ** (p + 1) * (1 + (x - t) * (c + dc) / (p + 2)) * inv(t)
                ),
                split,
            )
            defect = abs(signal - (main + dc * tail))
            assert defect < mp.mpf("1e-23")
            mx = max(mx, defect)
            if dc:
                assert abs(signal - main) > mp.mpf("1e-12")
                assert abs(signal - main) <= dc * x * x * (1 + mp.mpf("1e-25")) * 5
    print("s", float(s), "maximum absolute identity error", mp.nstr(mx, 6))


if __name__ == "__main__":
    for s in (one / 4, one / 16, one / 64):
        check(s)
