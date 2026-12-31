# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy>=2,<3"]
# ///
"""Independent checks of the geometric kernel and the profile inputs.
No finite test here measures limiting total variation on a sequence of surfaces.
"""

from math import asin, cos, cosh, erfc, exp, lgamma, log, pi, sin, sinh, sqrt

import numpy as np

B = log(2)
C = log(4)


def boost(a):
    return np.array([[cosh(a), sinh(a), 0], [sinh(a), cosh(a), 0], [0, 0, 1]])


def turn(angle):
    return np.array([[1, 0, 0], [0, cos(angle), -sin(angle)], [0, sin(angle), cos(angle)]])


def geometry(rng):
    # A change of direction at the endpoint followed by reverse travel.
    # The time component of the returned point is cosh(distance from origin).
    largest = 0
    for _ in range(2000):
        a = rng.uniform(0, 7)
        angle = rng.uniform(-pi, pi)
        value = (boost(a) @ turn(angle) @ boost(-a))[0, 0]
        assert abs(value - (1 + 2 * sinh(a) ** 2 * sin(angle / 2) ** 2)) < 5e-10
        k = int(a / B)
        delta = rng.uniform(-pi, pi) * 2 ** (-k)
        shifted = (boost(a) @ turn(delta) @ boost(-B * k))[0, 0]
        assert shifted < cosh(3)
        largest = max(largest, np.arccosh(max(shifted, 1)))
    print(
        f"2000 frame and reverse-trace checks, largest cell reconstruction error {largest:.5f} < 3"
    )


def information(T, p):
    # Numerical binomial summation of the TV-driving information quantile.
    h = -p * log(p) - (1 - p) * log(1 - p)
    sigma = sqrt(p * (1 - p)) * log((1 - p) / p)
    t0 = T * C / h
    window = C * sigma * sqrt(T) / (h**1.5)
    for x in (-1.0, 0.0, 1.0):
        k = int((t0 + x * window) / B)
        n = (k + 1) // 2
        m = int((T + n * log(1 - p)) / log((1 - p) / p))
        prob = exp(
            lgamma(n + 1) - lgamma(m + 1) - lgamma(n - m + 1) + m * log(p) + (n - m) * log(1 - p)
        )
        total = prob
        for j in range(m, 0, -1):
            prob *= j * (1 - p) / ((n - j + 1) * p)
            total += prob
            if prob < 1e-20:
                break
        expected = erfc(x / sqrt(2)) / 2
        print(f"T={T:6d} Cantor score at x={x:2.0f}  {total:.6f}, normal limit {expected:.6f}")
        assert abs(total - expected) < 0.015
    d = h / C
    d2 = -log(p * p + (1 - p) ** 2) / C
    assert d > d2 and 1 / d < 2.7 < 1 / d2
    print(f"TV time / T {1 / d:.6f}, squared-error time / T {1 / d2:.6f}")


def kernel(p):
    # At spectral parameter 0 the spherical function is the elliptic integral
    # (2/pi) exp(-r/2) K(1-exp(-2r)), evaluated via the AGM.
    centers = np.array([0.0])
    weights = np.array([1.0])
    previous = 0
    h2 = -log(p * p + (1 - p) ** 2) / C
    for m in range(1, 11):
        centers = np.r_[centers, centers + 3 * 4.0 ** (-m)]
        weights = np.r_[p * weights, (1 - p) * weights]
        if m < 6:
            continue
        a = m * C
        delta = np.abs(centers[:, None] - centers[None, :])
        r = 2 * np.arcsinh(sinh(a) * np.sin(pi * delta))
        u = np.ones_like(r)
        v = np.exp(-r)
        for _ in range(12):
            u, v = (u + v) / 2, np.sqrt(u * v)
        phi = np.exp(-r / 2) / u
        assert np.max(phi - (1 + r) * np.exp(-r / 2)) < 1e-12
        moment = (phi * weights[:, None] * weights[None, :]).sum()
        collision = (weights**2).sum()
        assert collision <= moment <= 20 * (1 + a) ** 2 * collision
        if previous > 0:
            slope = -log(moment / previous) / C
            print(
                f"{m:2d} digit cell centers, spherical multiplier quadratic decay slope {slope:.6f}, collision dimension {h2:.6f}"
            )
        previous = moment
    assert abs(slope - h2) < 0.02


def radii(t, n, rng):
    # Exact Pareto(1/2) renewals. Use the cosine law on the plane, not the
    # signed-height decomposition or a stable variate.
    elapsed = np.zeros(n)
    radius = np.zeros(n)
    active = np.arange(n)
    while len(active):
        lengths = rng.random(len(active)) ** (-2)
        keep = lengths <= t - elapsed[active]
        active = active[keep]
        b = lengths[keep]
        a = radius[active]
        elapsed[active] += b
        theta = rng.random(len(active)) * pi / 2
        y = np.cos(theta) ** 2 * (1 + np.exp(-2 * (a + b))) + np.sin(theta) ** 2 * (
            np.exp(-2 * a) + np.exp(-2 * b)
        )
        z = a + b + np.log(y)
        radius[active] = z + np.log((1 + np.sqrt(np.maximum(0, 1 - 4 * np.exp(-2 * z)))) / 2)
    assert np.all(0 <= radius) and np.all(radius <= elapsed + 1e-8)
    return radius, np.floor((t - elapsed) / B)


def flights(T, n, rng):
    y = (np.arange(40000) + 0.5) / 40000
    delay = 2 * (B - np.log1p(np.exp(-1 / y**2))).mean()
    kappa = delay / sqrt(pi)
    assert abs(kappa - 0.691818) < 1e-5

    def compare(label, score, p):
        observed = np.mean(score <= T)
        print(f"T={T:6d} {label:24s} {observed:.6f}, limit {p:.6f}")
        assert abs(observed - p) < 0.022
        return observed

    r, k = radii(1.5 * T, n, rng)
    compare("perfect", r, 2 * asin(sqrt(2 / 3)) / pi)
    compare("half dimension", r + np.ceil(k / 2) * B, 2 * asin(sqrt(1 / 3)) / pi)
    compare("uniform error", r + k * B, 0.0)
    r, k = radii(2 * T + kappa * sqrt(T), n, rng)
    # Exact integer-bit aperture 2^-floor(log2 V).
    score = r + np.maximum(0, k - int(T / B)) * B
    z = 1 / (2 * sqrt(2))
    expected = erfc(z) ** 2 / 2
    observed = compare("precision edge", score, expected)
    wrong = erfc(z) / 2
    print(f"Independent-clock shortcut {wrong:.6f}")
    assert abs(observed - wrong) > 0.08


if __name__ == "__main__":
    rng = np.random.default_rng(47631)
    geometry(rng)
    for T in (4096, 262144):
        information(T, 0.25)
    kernel(0.25)
    for T in (4096, 65536):
        flights(T, 40000, rng)
