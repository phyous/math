# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0", "scipy==1.18.1"]
# ///
"""A separate spatial binary check by integrating the regularized equations.

Use actual event detection and symmetric finite differences in all twelve
launch coordinates. The final gauge uses momentum and is nonsingular at
collision, unlike the launch gauge which uses the position.
"""

import numpy as np
from scipy.integrate import solve_ivp


def jac(z):
    a, b, c, d = z
    return 2 * np.array([[c, d, a, b], [-d, c, b, -a], [a, b, -c, -d]])


def closing_rotation(b):
    # A common complex phase sets the second real component to zero.
    u, v = b[:2] / np.linalg.norm(b[:2])
    return np.kron(np.eye(2), np.array([[u, v], [-v, u]]))


def transfer(Y, L, a0, s_end):
    x, y, p, P = Y.reshape(4, 3)
    norm = np.linalg.norm(x)
    k = (p @ p) / 2 - 4 / norm
    E = k + (P @ P) / 2
    z1 = np.sqrt((norm + x[2]) / 2)
    z = np.array([z1, 0, x[0] / (2 * z1), -x[1] / (2 * z1)])
    initial = np.r_[z, jac(z).T @ p, y, 0.0]

    def field(s, w):
        z = w[:4]
        return np.r_[w[4:8] / 4, 2 * k * z, (z @ z) * P, z @ z]

    def event(s, w):
        z, m, y = w[:4], w[4:8], w[8:11]
        r = np.sqrt((z @ z) ** 2 + y @ y)
        return (1 - a0 / r) * (0.5 * z @ m + y @ P) - L

    event.direction = 1
    event.terminal = True
    sim = solve_ivp(
        field,
        (0, s_end),
        initial,
        rtol=1e-12,
        atol=1e-13,
        events=event,
        method="DOP853",
    )
    assert sim.status == 1
    w = sim.y_events[0][0]
    z, m, y, t = w[:4], w[4:8], w[8:11], w[11]
    r = np.sqrt((z @ z) ** 2 + y @ y)
    u = z / np.sqrt(r)
    h = np.linalg.norm(y) / r
    eta = y / (r * h)
    assert eta[0] > 0.25
    c = r * h * (P[1:] - P[0] * eta[1:] / eta[0])
    b = np.sqrt(r) * m - 2 * r * (u @ u) * (eta @ P) * u / h
    A = closing_rotation(b)
    u, b = A @ u, A @ b
    assert abs(b[1]) < 1.0e-11
    # Eliminate u[1] by the zero vertical momentum constraint.
    assert abs(b[0] * u[1] + b[2] * u[3] - b[3] * u[2]) < 1.0e-10
    return np.r_[u[[0, 2, 3]], eta[1:], t, b[[0, 2, 3]], c, -E]


def test(previous):
    launch = np.array([0.0, 0.0, 1.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 2.0, 2.0, 0.0])
    s = (previous + 0.5) * np.pi / np.sqrt(2.0)
    r = np.hypot(1 + s, s)
    a0 = 0.35 * r
    L = (1 - a0 / r) * (2 + 4 * s)

    def f(v):
        return transfer(v, L, a0, s + 0.6)

    hit = f(launch)
    assert np.linalg.norm(hit[:3]) < 1.0e-10
    assert abs(hit[5] - s / 2) < 1.0e-10
    assert abs(hit[6:9] @ hit[6:9] - 32 * r) < 1.0e-8
    I = np.eye(6)
    O = 0 * I
    omega = np.block([[O, I], [-I, O]])

    def derivative(v):
        h = 1.0e-4
        return (
            8 * (f(launch + h * v) - f(launch - h * v))
            - (f(launch + 2 * h * v) - f(launch - 2 * h * v))
        ) / (12 * h)

    D = np.column_stack([derivative(v) for v in np.eye(12)])
    defect = D.T @ omega @ D - omega
    err = np.max(abs(defect))
    # Omitting the time pair should spoil the identity.
    D[[5, 11]] = 0.0
    control = np.max(abs(D.T @ omega @ D - omega))
    print(
        "impact",
        previous + 1,
        "max error",
        f"{err:.3g}",
        "no time pair",
        f"{control:.3g}",
    )
    assert err < 2.0e-6 and control > 1.0


for previous in (0, 2, 5):
    test(previous)
