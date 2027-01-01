# /// script
# requires-python = ">=3.12"
# dependencies = ["scipy==1.18.1"]
# ///
"""Independent radial shooting on the two-dimensional problem.
The spectrum here is the weighted Dirichlet comparison, not the full Maxwell field.
"""

from math import gamma, hypot, pi, sqrt

from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.special import j0, j1

L = brentq(j0, 2, 3, xtol=2e-15) ** 2


def shape(t, p):
    # x^p+h^p=1 in rescaled distance above the core edge and height.
    # Return x,h, -x', h', -x'/h. Quadratic time change removes
    # the end singularities when p>=3/2.
    u = 1 - t
    d = u ** (2 * p) + t ** (2 * p)
    a = d ** (1 / p)
    return (
        u * u / a,
        t * t / a,
        2 * u * t ** (2 * p - 1) / (d * a),
        2 * t * u ** (2 * p - 1) / (d * a),
        2 * u * t ** (2 * p - 3) / d,
    )


def area_fn(p, w):
    ellipse = quad(
        lambda t: hypot(w * shape(t, p)[2], shape(t, p)[3]),
        0,
        1,
        epsabs=2e-13,
        epsrel=2e-13,
    )[0]
    return ellipse - w * gamma(1 + 1 / p) ** 2 / gamma(1 + 2 / p)


def solve(T, p, w):
    a = w * T / 2
    core = 1 - a

    def eq(t, v, mu):
        x, h, f, _g, j = shape(t, p)
        r = core + a * x
        u, b = v  # b = r u_r / h
        return (-a * h * f * b / r, mu * a * j * r * u)

    def mismatch(mu):
        z = solve_ivp(
            eq, (0, 1), (0.0, -1.0), args=(mu,), method="DOP853", rtol=4e-13, atol=2e-15
        )
        assert z.success
        u, b = z.y[:, -1]
        q = core * sqrt(mu)
        return b * j0(q) + q * j1(q) * u

    mu = brentq(mismatch, 5.7, 6.4, xtol=2e-14)

    def rim(t):
        x, h, f, g, _ = shape(t, p)
        r = core + a * x
        return r * h * f, r * hypot(w * f, g)

    vol = pi * T * (core**2 + 2 * a * quad(lambda t: rim(t)[0], 0, 1, epsabs=1e-12)[0])
    surface = 2 * pi * (core**2 + T * quad(lambda t: rim(t)[1], 0, 1, epsabs=1e-12)[0])
    v = vol * (2 * pi / surface) ** 1.5
    return (mu * surface - 2 * pi * L) / (2 * L * v)


if __name__ == "__main__":
    worst = 0
    for p in (1.5, 2, 3, 4):
        for w in (0.5, 1, 1.5, 2.5):
            R = area_fn(p, w)
            assert R >= pi / 4 - 1e-12
            assert (abs(R - pi / 4) < 1e-9) == (p == 2 and w == 1)
            z = [solve(2.0 ** (-n), p, w) for n in (7, 10, 13, 16)]
            err = abs(z[-1] - R)
            worst = max(worst, err)
            assert err < 2e-4 and err < abs(z[0] - R) / 100
            print(p, w, *(f"{v:.8f}" for v in z), f"limit={R:.8f}", flush=True)
    print("Largest last-grid difference", worst)
