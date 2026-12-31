"""Through-shell rays, equivalent inverse branches, exact three-root recovery."""

from fractions import Fraction as F
from math import acos, cos, pi, sqrt, fsum


def branches(c):
    theta = acos(c / 2)
    w = sorted(2 * cos((theta + 2 * k * pi) / 3) for k in range(3))
    base = [1.08 + 0.01 * s for s in w]
    rates = [0.01 / (3 * s * s - 3) for s in w]
    a, b, d = base
    da, db, dd = rates
    prod = a * d / b
    prate = prod * (da / a + dd / d - db / b)
    total = a + d - b
    bump = 0.00025 * (1 - 4 * c * c) ** 3
    dr = -0.00025 * 24 * c * (1 - 4 * c * c) ** 2
    B = b + bump
    dB = db + dr
    S = total + B
    dS = da + dd + dr
    P = prod * B
    dP = prate * B + prod * dB
    gap = sqrt(S * S - 4 * P)
    A, D = (S - gap) / 2, (S + gap) / 2
    dA = (dP - A * dS) / gap
    dD = dS - dA
    distance = d - a
    assert abs((A - a) * (distance + bump - (A - a)) - bump * (prod - a)) < 2e-14
    assert abs((D - d) * (distance - bump + (D - d)) - bump * (d - prod)) < 2e-14
    assert 1.06 < A < B < D < 1.10 and dA > 0 > dB and dD > 0
    assert abs(A * D / B - prod) < 2.0e-14 and abs(A - B + D - total) < 2.0e-14
    dm2 = (total - prod) * bump / 2
    return (base, rates), ([A, B, D], [dA, dB, dD]), dm2


def rays(c, a):
    # Integrands in c for the parts that change. Sum over branches with
    # positive path length. No cumulative moments in the ray calculation.
    orig, alt, dm2 = branches(c)
    x = 1.04 + 0.005 * c
    r = sqrt(x - a)

    def terms(sets):
        u, du = sets
        m = [abs(d) / (2 * y) for d, y in zip(du, u)]
        s0 = fsum(m)
        s1 = fsum(d * y for d, y in zip(m, u))
        m1 = fsum(d * (y - x) for d, y in zip(m, u))
        m2 = fsum(d * (y - x) ** 2 for d, y in zip(m, u))
        t1 = fsum(d * y * (y - x) for d, y in zip(m, u))
        return [s0 / r, x * s0 / r, s1 / r, 0.5 * m1 / r**3, 0.75 * m2 / r**5, 0.5 * t1 / r**3]

    vals = [v - u for u, v in zip(terms(orig), terms(alt))]
    # Second calculation, integrating by parts in the cumulative moments.
    return vals + [0.005 * 15 / 8 * dm2 / r**7, 0.005 * 3 / 4 * dm2 / r**5]


def integrate(a, n=2048):
    vals = [rays(j / n - 0.5, a) for j in range(n + 1)]
    return [
        fsum(v * (1 if i in (0, n) else 4 if i % 2 else 2) for i, v in enumerate(col)) / (3 * n)
        for col in zip(*vals)
    ]


def local_recovery():
    # Independent exact reconstruction from three endpoint summaries.
    # Input is product ratio, alternating sum and alternating square sum.
    for t in range(1, 60):
        a, b, c = F(1061 + t, 1000), F(1122 + t, 1000), F(1200 + 3 * t, 1000)
        p = a * c / b
        s = a + c - b
        q = a * a + c * c - b * b
        B = (q - s * s) / (2 * (s - p))
        assert B == b and s + B == a + c and p * B == a * c
        B2 = B + F(1, 4000)
        q2 = (s + B2) ** 2 - 2 * p * B2 - B2**2
        assert q2 > q
    print("59 rational three-branch inversions passed")


def run():
    local_recovery()
    change = 6371e3 * (sqrt(1.08025) - sqrt(1.08))
    assert 765 < change < 768
    print("middle height change at t=1.04 in m", round(change, 3))
    for a in (0.0, 0.5, 0.9, 0.99):
        u = integrate(a)
        err = max(abs(t) for t in u[:4])
        assert err < 1.0e-12
        assert u[4] > 0 and u[5] > 0
        assert abs(u[4] / u[6] - 1) < 3.0e-6
        assert abs(u[5] / u[7] - 1) < 3.0e-6
        # c times group delay is measured in Earth radii, zeta = (f0/f)^2.
        derivative = -2 * u[5] * 6371e3 / 299792458.0
        print(
            f"p^2={a:.2f}, equal channels residual {err:.2g}, "
            f"angle/p second derivative {u[4]:.7g}, "
            f"group delay slope {derivative * 1e12:.7g} ps per log frequency"
        )


if __name__ == "__main__":
    run()
