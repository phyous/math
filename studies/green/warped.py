# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0", "scipy==1.18.1"]
# ///
"""Independent screened Green check. Run with scipy."""

import math as m

from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.special import i0e, k0e

pi = m.pi


def H(r):
    u = m.cosh(r)
    l = m.log(1 / m.tanh(r / 2))
    return (u * l - 1) / (2 * pi), (m.sinh(r) * l - u / m.sinh(r)) / (2 * pi)


def F(r):
    return -2 * pi * m.sinh(r) * H(r)[1]


def intq(f, left, right):
    return quad(f, left, right, epsabs=1e-11, limit=300)[0]


def check(tau, c, R=1.5):
    a, b = c - 0.15, c + 0.15

    def rhs(r, y):
        f, g, h, k, n, p = y
        s = 1 - ((r - c) / 0.15) ** 2
        forcing = 0 if s < 0.001 else tau * m.exp(-1 / s)
        return g, f - forcing, k, 2 * h - g * k / f, p, 2 * n - g * p / f

    sol = solve_ivp(
        rhs,
        (a, b),
        (m.sinh(a), m.cosh(a), *H(a), m.cosh(a), m.sinh(a)),
        method="DOP853",
        rtol=1e-12,
        atol=1e-14,
        dense_output=True,
        max_step=0.01,
    )
    assert sol.success
    f, g, h, k, n, p = sol.y[:, -1]
    scale = m.sqrt(g * g - f * f)
    z = m.atanh(f / g) - b
    l = H(b + z)[1] / H(b + z)[0]
    alpha = (l * h - k) / (p - l * n)
    beta = (h + alpha * n) / H(b + z)[0]
    U, V = H(b + z)
    d = (p - n * m.tanh(b + z)) / (V - U * m.tanh(b + z))
    u = (n - d * U) / m.cosh(b + z)

    def geom(r):
        if r < a:
            f, _g, h, k, n, p = m.sinh(r), m.cosh(r), *H(r), m.cosh(r), m.sinh(r)
        elif r <= b:
            f, _g, h, k, n, p = sol.sol(r)
        else:
            h, k = H(r + z)
            return scale * m.sinh(r + z), beta * h, beta * k, u * m.cosh(r + z) + d * h
        return f, h + alpha * n, k + alpha * p, n

    r0 = brentq(lambda x: geom(x)[1] - H(R)[0], R / 2, 5, xtol=1e-14)

    def integ(fun, end):
        return sum(
            intq(fun, x, y)
            for x, y in zip((0, a, b), (min(end, a), min(end, b), end))
            if x < y
        )

    def defect(r, which):
        f, g, dg, n = geom(r)
        t = brentq(lambda x: H(x)[0] - g, r / 10, r * 1.01, xtol=1e-14)
        e = 1 - (dg / H(t)[1]) ** 2
        assert min(t, e, r - t) > -1e-10
        return 2 * pi * f * e / F(t) * (2 * g if which == 0 else n * F(R))

    delta = 1 + 2 * pi * geom(r0)[0] * geom(r0)[2] / F(R)
    E = 2 * pi * integ(lambda r: geom(r)[0] * geom(r)[3], r0) - pi * m.sinh(R) ** 2
    vol = 2 * pi * (m.cosh(R) - 1 - integ(lambda r: geom(r)[0], R))
    dnum = integ(lambda r: defect(r, 0), r0)
    enum = integ(lambda r: defect(r, 1), r0)
    assert abs(delta - dnum) < 2e-9 and abs(E - enum) < 2e-9
    assert min(delta, E) > 0 and vol >= -1e-10
    assert vol <= delta * (2 * pi * (m.cosh(R) - 1) + F(R) / (2 * H(R)[0])) + 1e-10
    print(
        f"tau={tau:.4g} location={c:.3g} delta/tau {delta / tau:.8g} E/tau {E / tau:.8g} vol/tau {vol / tau:.8g}"
    )
    return delta / tau, E / tau, vol / tau


if __name__ == "__main__":
    a, b, c = [check(e, 0.55) for e in (0.05, 0.005, 0.0005)]
    assert all(abs(y - z) < 0.01 * z for y, z in zip(b, c))
    assert abs(check(0.1, 3.4)[2]) < 1e-9
    approx = 2 * intq(lambda x: x * i0e(x) * k0e(x) ** 2 * m.exp(-x), 0, 80)
    assert abs(approx - 2 * pi / (3 * m.sqrt(3))) < 1e-9
    print("Flat surface ratio", approx)
