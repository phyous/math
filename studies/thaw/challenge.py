# /// script
# requires-python = ">=3.12"
# dependencies = ["scipy==1.18.1"]
# ///
"""Numerical cross-check in log pressure on a different section. No interval claims."""

from math import atan, exp, log, pi, tanh

import numpy as np
from scipy.integrate import solve_ivp


def cross(t, y):
    return y[0]


cross.direction = 1


def turns(u, method, tol, alpha, sec, norm, passes):
    # x = T-273. y = log of pressure relative to the 0.3 mbar standard.
    def f(t, a):
        x, y, z = a[:3]
        w = 0.5 + atan(x * 0.2) / pi
        wx = 5 / pi / (25 + x * x)
        drive = tanh((x - 2) / 10)
        d = exp((x - 15) * 0.1 - 0.5 * y) * 70 / 300000
        c = norm * exp(-y) / 300000
        g = sec / 2e8
        h = [
            g
            * (
                136.5 * (1 + w)
                - (1365 / 4) * (1 - alpha)
                - 2.2 * (x - 15)
                + 8 * y
                - 50 * z
            ),
            c - w * d,
            0.001 * (drive - z),
        ]
        A = np.array(
            [
                [g * (136.5 * wx - 2.2), 8 * g, -50 * g],
                [-d * (wx + 0.1 * w), 0.5 * w * d - c, 0],
                [0.0001 * (1 - drive**2), 0, -0.001],
            ]
        )
        return np.concatenate((h, (A @ a[3:].reshape((3, 2))).ravel()))

    # Independent changes of log pressure and feedback at the initial crossing.
    y0 = np.array([0.0, *u, 0.0, 0.0, 1.0, 0.0, 0.0, 1.0])
    cross.terminal = passes + 1
    s = solve_ivp(
        f, (0, 26000), y0, rtol=tol, atol=tol * 0.01, method=method, events=cross
    )
    assert s.success and len(s.t_events[0]) == passes + 1
    y = s.y_events[0][-1]
    B = y[3:].reshape(3, 2)
    v = f(0.0, y)[:3]
    assert v[0] > 0
    P = B[1:] - np.outer(v[1:] / v[0], B[0])
    return y[1:3], P, s.t_events[0]


def cycle(method, tol, alpha, sec, norm, passes):
    u = np.array(
        [log(0.8627456 / 0.3), -0.783063]
        if passes == 3
        else [log(0.8665162 / 0.3), -0.78298944]
    )
    for i in range(7):
        a, B, t = turns(u, method, tol, alpha, sec, norm, passes)
        if np.linalg.norm(a - u) < 1.0e-9:
            break
        u = u - np.linalg.solve(B - np.eye(2), a - u)
    else:
        raise AssertionError("Cycle did not close")
    return u, a, B, t


if __name__ == "__main__":
    w = 0.5 + atan(3) / pi
    for alb, outgas, passes in [(0.241, 62.831, 3), (0.6 - 0.4 * w, 70 * w, 4)]:
        for year in (31557600, 31536000):
            prior = None
            for alg, tol in [("LSODA", 3.0e-12), ("DOP853", 2.0e-11)]:
                u, a, B, t = cycle(alg, tol, alb, year, outgas, passes)
                signature = np.r_[u, t[-1], np.trace(B), np.diff(t)]
                assert abs(np.linalg.det(B)) < 2e-7
                assert max(abs(np.linalg.eigvals(B))) < 0.45
                assert np.ptp(np.diff(t)) > 100
                assert abs(t[-1] - {3: 15203, 4: 20325}[passes]) < 2
                if prior is not None:
                    assert np.allclose(signature, prior, rtol=1e-6, atol=1e-7)
                prior = signature
                print(
                    year,
                    passes,
                    alg,
                    "p f",
                    0.3 * exp(u[0]),
                    u[1],
                    "residual",
                    np.linalg.norm(a - u),
                    "period",
                    t[-1],
                    "trace",
                    np.trace(B),
                    "intervals",
                    np.diff(t),
                    flush=True,
                )
