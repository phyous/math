# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0", "scipy==1.18.1"]
# ///
"""An independent numerical price test for normalized equal-revenue items.

Bromwich inversion of the exact finite-m transform, with a positive
real shift to avoid subtracting almost equal probabilities. The
stationary point search is local, not a global optimization proof.
"""

from math import exp, log, pi, sqrt

import numpy as np
from scipy.optimize import brentq
from scipy.special import exp1, roots_legendre


def transform(w, m):
    # The summand transform equals 1+y/m. Use log1p by series
    # to retain digits when the number m is extremely large.
    x = w / m
    y = np.expm1(-x) * m - w * exp1(x)
    z = y / m
    assert np.max(np.abs(z)) < 0.005
    a = 0.0
    for j in range(9, 0, -1):
        a = 1.0 / j - z * a
    return y * a


def experiment(k, n, cut):
    m = 10.0**k
    L = log(m)
    z = log(L)
    grid, weight = roots_legendre(n)
    weight = weight * cut / (2 * pi)

    def evaluate(s):
        w = s + 0.5j * cut * (grid + 1)
        x = L - log(s) - np.euler_gamma
        a = np.exp(w * x + transform(w, m))
        prob = weight @ (a / w).real
        dens = weight @ a.real
        return x, prob, dens

    def condition(s):
        x, f, d = evaluate(s)
        return x * d + f - 1

    station = brentq(condition, 0.5 * z, 1.8 * z)
    x, f, d = evaluate(station)
    assert condition(0.99 * station) > 0 and condition(1.01 * station) < 0
    assert 0 < f < 0.5 and d > 0
    prob = f * sqrt(2 * pi * station) * exp(station)
    dens = d * sqrt(2 * pi / station) * exp(station)
    T = L - log(z) - np.euler_gamma
    fine = T - (0.5 * log(z) + 1 - 0.5 * log(2 * pi)) / z
    price = x * (1 - f)
    assert abs(prob - 1) < 0.22 and abs(dens - 1) < 0.03
    # An independent way to isolate the constant from the real transform.
    # At s=z, -log E[e^(-s S)]/s - 1 = T + O(s L^2/m).
    # Use the exact one-good transform on the real axis with log1p.
    scalar = -m * np.log1p(np.expm1(-z/m) - (z/m) * exp1(z/m)) / z - 1
    tol = 2*z*L*L/m + 2e-11
    assert abs(scalar-T) < tol, "real transform versus claimed leading expression"
    assert 0.13 < T-price < 0.17, "leading correction range"
    assert -0.08 < fine-price < -0.009, "refined correction range"
    assert abs(price - fine) < abs(price - T)
    return np.array([station, x, price, T - price, fine - price, prob, dens])


print(
    "exponent, stationary s, offer, revenue, T-revenue, refined-revenue, scaled CDF, scaled density"
)
last = 1.0
for k in [6, 10, 20, 40, 80, 160, 240, 300]:
    a = experiment(k, 180, 55)
    b = experiment(k, 360, 100)
    err = np.max(abs(a - b))
    assert err < 2.0e-8, err
    print(k, *[round(float(v), 8) for v in b])
    assert abs(b[5] - 1) < last
    last = abs(b[5] - 1)
