# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0", "scipy==1.18.1"]
# ///
"""Independent comparison at fixed Janus metrics using (21).

Recover the angular integral from Basu and Jejjala arXiv:2611.29699
(S43)-(S50), then integrate the scalar decaying mode from infinity.
Tests the concentration limit, not any finite-angle physical saddle.
"""

from math import atanh, cosh, gamma, log, pi, sinh, sqrt

import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import loggamma, roots_legendre

base = 9 / 4
exact = pi * (gamma(0.25) / gamma(0.75)) ** 2 / 4 - 1


def angular(N, end):
    v, w = roots_legendre(N)
    step = log(1 + end) / 2
    p = np.expm1((v + 1) * step)
    t = base + p * p
    ls = pi * p + np.log(-np.expm1(-2 * pi * p)) - log(2)
    rho = np.exp(np.log(p) + ls + 4 * loggamma(0.25 + 0.5j * p).real - log(4 * pi**3))
    mass = (p + 1) * step * w * pi * rho / t
    # As p grows, pi*rho tends to 1. Correct only leading tails.
    assert abs(sum(mass) + 1 / end - 1) < 2 / end**3
    assert abs(mass @ (base / p**2) + base / (3 * end**3) - exact) < 1e-8
    return t, mass


def compare(beta, N, end, tol):
    q = sqrt(1 - beta * beta)
    B = atanh(q) / q
    s2 = (1 + beta) / 2
    phi = (1 - beta * beta) / (2 * s2**2)
    t, mu = angular(N, end)
    modes = np.r_[base, t]

    # a=-z'/z for the right-decaying radial solution.
    def rhs(r, a):
        f = (1 + beta * cosh(2 * r)) / 2
        return a * a - (2 * beta * sinh(2 * r) * a + modes) / f

    stop = 16 + 0.5 * log(1 / beta)
    sol = solve_ivp(
        rhs,
        (stop, 0),
        np.full(len(modes), 4.0),
        method="DOP853",
        atol=tol * 0.01,
        rtol=tol,
        t_eval=[0],
    )
    assert sol.success
    d = phi / (2 * sol.y[:, 0])
    db = d[0]
    dt = d[1:]
    gap = t * dt - base * db
    assert np.min(gap) > 0 and max(dt) < db < (B - 1) / 2
    gain = base * dt * db / gap
    assert min(gain - base * db / (t - base)) > 0
    # d_t ~ phi(0)*sqrt(f(0))/(2p). Omitted mass in gain O(end^-3).
    single = B - 2 * (mu @ dt + phi * sqrt(s2) / (4 * end**2))
    limit = B + 2 * (mu @ gain + base * db / (3 * end**3))
    assert sqrt(s2) < s2 * single < s2 * B
    assert B + 2 * exact * db < limit < B + (B - 1) * exact
    return np.array([s2 * single, s2 * B, s2 * limit, limit / B])


for beta in (0.15, 0.35, 0.5, 0.8, 0.95):
    a = compare(beta, 62, 90, 1.0e-8)
    b = compare(beta, 88, 180, 4.0e-10)
    print(
        "beta",
        beta,
        "single, ceiling, localized limit, ratio",
        b,
        "shift",
        max(abs(b - a)),
    )
    assert max(abs(b - a)) < 1.0e-5
    if beta == 0.5:
        assert abs(b[0] - 0.98287) < 0.00002
