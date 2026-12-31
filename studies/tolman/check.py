# /// script
# requires-python = ">=3.12"
# dependencies = ["scipy==1.18.1", "numpy==2.6.0", "iapws==1.5.5"]
# ///
"""Numerical diagnostics for spherical critical profiles and a bulk-data closure."""

import math
from math import prod
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from iapws import IAPWS97 as w, iapws97 as z, _iapws97Constants as c


def layer(u):
    """Potential, derivative, cutoff and derivative for the explicit smooth model."""
    if u <= -0.5:
        return (1 + u) ** 2 / 2, 1 + u, 0.0, 0.0
    if u >= 0.5:
        return (1 - u) ** 2 / 2, u - 1, 0.0, 0.0
    t = u + 0.5
    y, z = math.exp(-1 / t), math.exp(-1 / (1 - t))
    w = y / (y + z)
    wp = 0 if not (y * z) else y * z / (y + z) ** 2 * (1 / t**2 + 1 / (1 - t) ** 2)
    return (
        (1 + u * u) / 2 + (1 - 2 * w) * u,
        u + 1 - 2 * w - 2 * u * wp,
        4 * w * (1 - w),
        4 * wp * (1 - 2 * w),
    )


def area(f):
    return 2 * quad(f, 0, 0.5, epsabs=1e-13, epsrel=1e-13)[0]


gamma = area(lambda u: math.sqrt(2 * layer(u)[0])) + 0.25
alpha = area(lambda u: 2 * layer(u)[0] * layer(u)[2]) / gamma
assert abs(gamma - 1.03103714042) < 1e-10 and abs(alpha - 0.32367712224) < 1e-10


def shoot(R, lam):
    """Match exact bulk tails, integrating only the middle layer and its two observables."""
    M = 2

    def mid(mu, stats=False):
        vl = (-0.5 - mu) * (1 / math.tanh(R) - 1 / R)

        def rhs(x, y):
            u, v, b, g = y
            r = R + x
            w, wp, c, cp = layer(u)
            a = (
                r * r * (wp - mu)
                - 2 * r * v
                - 6 * lam * c * v * v
                - 4 * lam * r * cp * v**3
                - 12 * M * c * cp * v**4
            ) / (r * r + 12 * lam * r * c * v + 24 * M * c * c * v * v)
            return (
                v,
                a,
                r * r * (w + v * v / 2 - mu * (1 + u) + mu * mu / 2)
                + 2 * lam * r * c * v**3
                + 2 * M * c * c * v**4,
                r * r * (1 + u - mu),
            )

        def event(x, y):
            return y[0] + 0.5

        event.terminal = True
        sol = solve_ivp(
            rhs,
            (0, 4),
            [0.5, vl, 0.0, 0.0],
            events=event,
            rtol=3e-13,
            atol=1e-14,
            method="DOP853",
            max_step=0.03,
        )
        assert sol.status == 1, (R, lam, mu)
        S = R + sol.t[-1]
        u, v, b, g = sol.y[:, -1]
        vv = (0.5 - mu) * (-1 - 1 / S)
        if not stats:
            return v - vv
        # Full excess grand potential and adsorption divided by 4 pi.
        B = (
            R * R * (-0.5 - mu) * vl / 2
            - 2 * mu * R**3 / 3
            + b
            - S * S * (0.5 - mu) * vv / 2
        )
        G = 2 * R**3 / 3 + R * R * vl + g - S * S * vv
        rs = (3 * B / mu) ** (1 / 3)
        re = (1.5 * G) ** (1 / 3)
        return rs, re - rs, (1 - mu * rs / gamma) * rs / 2

    mu = brentq(mid, 0.87 * gamma / R, 1.13 * gamma / R, xtol=5e-17, rtol=1e-15)
    rs, g, h = mid(mu, 1)
    return R, mu, rs, g, h


def droplets():
    print("planar tension", gamma, "Tolman slope", alpha)
    for lam in [-1, 0, 1]:
        vals = []
        for R in [50, 100, 200, 400, 800, 1600]:
            _, mu, rs, g, h = shoot(R, lam)
            assert 0 < mu and rs > R and abs(mu * R - gamma) < 0.1
            print(
                f"lambda={lam:2} R={R:4} Rs={rs:.8f} Re-Rs={g:.8f} tension shift={h:.8f}"
            )
            vals.append((g, h))
        for j in range(2):
            assert abs(vals[-1][j] - lam * alpha) < 0.0015
            assert abs(2 * vals[-1][j] - vals[-2][j] - lam * alpha) < 1e-5


def water():
    T = 300
    l = w(T=T, x=0)
    v = w(T=T, x=1)
    r = v.rho / l.rho
    k = l.xkappa
    gamma = l.sigma

    def dp(i):
        return sum(
            n
            * prod((m - j) / (-16.53) for j in range(i))
            * (7.1 - l.P / 16.53) ** (m - i)
            * (1386 / T - 1.222) ** j
            for m, j, n in zip(c.Region1_Li, c.Region1_Lj, c.Region1_n)
        )

    d1, d2, d3 = map(dp, [1, 2, 3])
    A = (d3 / d2 - 2 * d2 / d1) / k
    B = r * v.xkappa / k - 1
    scale = 1e4 * gamma * k
    print(
        "r, liquid and vapor compressibility (/MPa), tension (N/m), length (Å)",
        r,
        k,
        v.xkappa,
        gamma,
        scale,
    )
    assert abs(-d2 / d1 - k) < 1e-15
    assert abs(A * scale / 2 + 0.71257349) < 1e-7
    C = (A - B) / (1 - r) ** 2
    print("A, B, C, closure in angstroms", A, B, C, A * scale / 2)
    for tau in [0.1, 0.01]:
        ends = sorted(
            (A - C * t) * scale / 2 for t in [-tau / (1 - tau), tau / (1 + tau)]
        )
        print("ratio tolerance", tau, "sharp limiting interval", list(map(float, ends)))
        if tau == 0.1:
            assert -1.064 < ends[0] < -1.063 and -0.426 < ends[1] < -0.425
    print(
        "max ratio to give 0.004 A around closure", 0.004 / (0.004 + abs(C) * scale / 2)
    )
    # Anchored isothermal IF97 increments. The Region 2 function is
    # continued slightly above saturation for this diagnostic.

    for D in [-1.1, -0.90, -0.713, -0.55, -0.4]:
        d = D / scale
        ratio = (A - 2 * d) / ((A - B) / (1 - r) ** 2 - (A - 2 * d))
        print("D", D, "lim", ratio)
        for R in [19.5, 33.375, 47.25, 61.125, 75]:
            h = 2000 * gamma * k / R
            p = h * (1 - h * d) / k

            def g(f, P):
                a = f(T, P)
                return a["h"] - T * a["s"]

            def dif(eta):
                return (g(z._Region2, v.P + eta) - g(z._Region2, v.P)) - (
                    g(z._Region1, l.P + eta + p) - g(z._Region1, l.P)
                )

            m = brentq(dif, 0, v.P / 2, xtol=1e-16)
            q = k * m
            S1 = q * (-2 + 2 * r + r * A * q) + 2 * h * r * (1 + A * q)
            S2 = h * h * r * (A - 2 * d - 2 * A * q * d)
            if D in [-0.9, -0.55]:
                assert abs(S2 / S1) < 0.057 and abs(k * (p + m)) < 0.0034
                print("  R nm", R, "liquid increment", k * (p + m), "ratio", S2 / S1)
            assert abs(S2 / S1 - ratio) < 0.0031


def test_balance():
    # Exact second-order substitutions, including a family in which
    # the retained mixed balance is correct through h squared.
    from fractions import Fraction as F

    for r, A, B in [(F(1, 10), 9, 9), (F(1, 4), -4, 11), (F(1, 50), 2, 10000)]:
        for d in [-2, 0, 2, F(A, 2)]:
            a = r / (1 - r)
            b = a * (-d + B / (2 * (1 - r) ** 2))
            s1 = 2 * (r - 1) * b + r * A * a * a + 2 * r * A * a
            s2 = r * (A - 2 * d)
            assert s1 + s2 == r * (A - B) / (1 - r) ** 2
            if A == B:
                assert s1 == -s2
            if r == F(1, 50):
                assert abs(s2 / s1) < F(1, 1000)
    print("exact mixed balances", 12)


if __name__ == "__main__":
    test_balance()
    droplets()
    water()
