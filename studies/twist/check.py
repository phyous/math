# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0","scipy==1.18.1"]
# ///
"""Outage thresholds for an oscillator ring. No external data or services."""

from math import pi

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import erfc, roots_legendre


def normtime(tau):
    r = np.arange(1, 193, 2)
    a = (pi * r) ** 2
    h = np.exp(-tau * a)
    return 8 * np.sum(h / a), -8 * np.sum(h), np.sum(h * (-4 + 2 * tau * a)) / 3


def heat(z, x, derivative=False):
    """Return H or -dH/dz, using reflected Gaussians at short times."""
    y = x[None, :]
    t = z[:, None]
    v = np.empty((len(z), len(x)))
    small = z < 0.002
    q = t[small]
    if derivative:

        def edge(r):
            return r * np.exp(-r * r / (4 * q)) / (2 * np.sqrt(pi * q**3))

        v[small] = edge(y) + edge(1 - y)
    else:
        v[small] = 1 - erfc(y / (2 * np.sqrt(q))) - erfc((1 - y) / (2 * np.sqrt(q)))
    r = np.arange(1, 101, 2)
    a = (pi * r) ** 2
    coeff = 4 / (pi * r)
    if derivative:
        coeff *= a
    v[~small] = (np.exp(-t[~small] * a) * coeff) @ np.sin((pi * r[:, None]) * y)
    return v


def integral(tau, n):
    v, w = roots_legendre(n)
    s = (v + 1) / 2
    z = tau * np.sin(pi * s / 2) ** 2
    jac = tau * pi / 2 * np.sin(pi * s)
    v, x = roots_legendre(2 * n)
    f = heat(z, (v + 1) / 2) ** 3
    g = heat(tau - z, (v + 1) / 2, True)
    return (jac * w) @ (f * g) @ x / 4


def predict(q, k):
    tau = brentq(lambda t: normtime(t)[0] - (2 * k + 1) / (2 * q), 1e-5, 1, xtol=1e-15)
    _, deriv, diff = normtime(tau)
    a = integral(tau, 72)
    b = integral(tau, 144)
    assert abs(a - b) < 1e-8
    c = -(diff + (2 * pi * q) ** 2 * b / 6) / deriv
    print(
        f"q={q}, level {k + 1}→{k}, tau={tau:.12g}, integral={b:.12g}, open-chain constant {c:.11g}, predicted switch constant {c - 0.75:.11g}",
        flush=True,
    )
    lam = (pi * np.arange(1, 193, 2)) ** 2
    coeff = 9 / 32 * (8 * np.sum(lam * np.exp(-tau * lam))) / deriv
    print(f"  next advance coefficient {coeff:.9g}")
    return tau, c, coeff


def open_chain(n, q, end, method="LSODA"):
    u0 = np.full(n - 1, 2 * pi * q / n)

    def slope(t, u):
        h = np.sin(u)
        v = -2 * h
        v[1:] += h[:-1]
        v[:-1] += h[1:]
        return v

    if method == "LSODA":
        opts = {"lband": 1, "uband": 1}
    else:
        from scipy.sparse import diags

        opts = {"jac_sparsity": diags([1, 1, 1], [-1, 0, 1], (n - 1, n - 1), dtype=float)}
    sol = solve_ivp(
        slope, (0.0, end), u0, method=method, atol=2e-15, rtol=3e-12, dense_output=True, **opts
    )
    assert sol.success
    return sol.sol


def outcome(initial, k):
    """Use original node phases after reconnecting, with no sine linearization."""
    theta = np.r_[0.0, np.cumsum(initial)]

    def velocity(t, y):
        h = np.sin(np.roll(y, -1) - y)
        return h - np.roll(h, 1)

    def e(t, ph):
        return abs(ph[-1] - ph[0] - (2 * k + 1) * pi) - 1.7

    e.terminal = True
    e.direction = 1
    sol = solve_ivp(velocity, (0.0, 35.0), theta, method="DOP853", rtol=2e-12, atol=1e-14, events=e)
    assert sol.success and sol.status == 1
    ph = sol.y[:, -1]
    d = np.angle(np.exp(1j * (np.roll(ph, -1) - ph)))
    assert np.max(np.abs(d)) < pi / 2
    # At this point all differences are in the attracting monotone arc.
    answer = round(d.sum() / (2 * pi))
    assert answer in (k, k + 1)
    return answer - k


def measure(n, q, k, pred, method="LSODA"):
    tau, c, _coeff = pred
    center = tau * n * n
    end = center * 1.7 + 5
    sol = open_chain(n, q, end, method)
    mid = (2 * k + 1) * pi
    t0 = brentq(lambda z: sol(z).sum() - mid, 0, end)
    grad = sol(t0)
    edge = n * n * grad[0]
    limit = -pi * q * normtime(tau)[1]
    assert abs(edge / limit - 1) < 0.07
    lo = 0.1
    hi = 1.4
    assert outcome(sol(t0 - lo), k) == 0
    assert outcome(sol(t0 - hi), k) == 1
    for _ in range(24):
        m = (lo + hi) / 2
        if outcome(sol(t0 - m), k):
            hi = m
        else:
            lo = m
    cstar = (lo + hi) / 2
    print(
        f"  {n=:4d} {method:5s} midpoint correction {t0 - center:+.9f} advance {cstar:.7f} switch error {t0 - center - cstar - (c - 0.75):+.7f} edge ratio {edge / limit:.8f} scaled {(cstar - 0.75) * n * n:+.6g}",
        flush=True,
    )
    return t0 - center, cstar


def main():
    assert __debug__
    for q, k in [(1, 0), (2, 0), (2, 1), (3, 2)]:
        pred = predict(q, k)
        sizes = (64, 128, 256, 512)
        data = [measure(n, q, k, pred) for n in sizes]
        assert abs(data[-1][1] - 0.75) < 0.02
        assert abs(data[-1][0] - pred[1]) < 0.02
        assert abs((data[-1][1] - 0.75) * 512**2 - pred[2]) < 0.25
        if q == 1:
            alt = measure(128, q, k, pred, "BDF")
            assert abs(alt[0] - data[1][0]) < 1e-6
            assert abs(alt[1] - data[1][1]) < 3e-5


if __name__ == "__main__":
    main()
