# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0", "scipy==1.18.1"]
# ///
"""Off-axis Weyl and moving three-body collision diagnostics."""

import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_hermitenorm


def weyl():
    # Pull back a plane wave exp(i Re z^3 / h) by the cubic map.
    # Take a Gaussian in Weyl momentum centered at grad Re z^3 + offset.
    # Midpoint in z factors out. Kernel expectation normalized by its
    # midpoint mass is a Gaussian average over the scaled difference.
    u, w = roots_hermitenorm(56)
    d = u[:, None] + 1j * u[None, :]
    ww = w[:, None] * w[None, :] / (2 * np.pi)
    for lam in (1.1 + 0.4j, 0.7 - 0.9j, 1.5 + 0.9j):
        aff = (lam.conjugate() * d).real
        a0 = np.exp(-(abs(lam) ** 2) / 2)
        a2 = -(lam**3).real * a0 / 4
        errors = []
        for h in (0.08, 0.04, 0.02, 0.01):
            z = 0.46 + 0.11j
            diff = (((z + 0.5 * h * d) ** 3 - (z - 0.5 * h * d) ** 3) / h).real
            phase = aff + (3 * z * z * d).real - diff
            val = (ww * np.exp(1j * phase)).sum()
            assert abs(val.imag) < 1e-13
            errors.append(abs(val.real - a0 - a2 * h**2))
        ratio = np.array(errors[:-1]) / np.array(errors[1:])
        print("cubic Weyl remainder ratios", lam, ratio)
        assert abs(ratio[-1] - 16) < abs(ratio[0] - 16) and abs(ratio[-1] - 16) < 0.1


def offaxis(k):
    # Three equal masses. q=(q1−q2)/√2, y=(q1+q2−2q3)/√6.
    # Both pair potentials involving the third mass vary during passage.
    beta = 2 - 2 / k
    kap = 2 ** (-beta / 2)
    tau = 0.45
    dt = 0.02

    def work(q, y):
        gq = np.zeros(2)
        gy = np.zeros(2)
        V = 0
        for t in (-1, 1):
            a, b = t / np.sqrt(2), np.sqrt(1.5)
            z = a * q + b * y
            z2 = z @ z
            V -= z2 ** (-beta / 2)
            F = beta * z * z2 ** (-1 - beta / 2)
            gq += a * F
            gy += b * F
        return V, gq, gy

    def matrix(z):
        a, b = z
        return np.array([[a, -b], [b, a]])

    def pair(z):
        M = np.linalg.matrix_power(matrix(z), k - 1)
        return M @ z, k * M

    def rhs(s, u):
        x, y, w, v, _t, H = u[:2], u[2:4], u[4:6], u[6:8], u[8], u[9]
        q, D = pair(x)
        W, dq, dy = work(q, y)
        f = (x @ x) ** (k - 1)
        df = (2 * k - 2) * x * (x @ x) ** (k - 2)
        return np.r_[
            w / k**2, f * v, -df * (H + v @ v / 2 + W) - f * D.T @ dq, -f * dy, f, 0.0
        ]

    def physical(u):
        q, D = pair(u[:2])
        return np.r_[q, u[2:4], np.linalg.solve(D.T, u[4:6]), u[6:8]]

    def section(u, sgn):
        def event(s, u):
            return u[8] - sgn * dt

        event.terminal = True
        z = solve_ivp(
            rhs,
            (0.0, 10.0 * sgn),
            u,
            method="DOP853",
            events=event,
            rtol=4e-14,
            atol=1e-15,
        )
        assert z.status == 1
        return physical(z.y[:, -1])

    def forward(p):
        q, y, w, v = p[:2], p[2:4], p[4:6], p[6:8]
        root = complex(*q) ** (1 / k)
        x = np.array([root.real, root.imag])
        _, D = pair(x)
        H = (w @ w + v @ v) / 2 - kap * (q @ q) ** (-beta / 2) + work(q, y)[0]
        return section(np.r_[x, y, D.T @ w, v, -dt, -H], 1)

    center = np.r_[
        0,
        0,
        2.7,
        -0.3,
        k * np.sqrt(2 * kap) * np.array([np.cos(0.41), np.sin(0.41)]),
        0.2,
        0.5,
        0.0,
        tau,
    ]
    start = section(center, -1)
    end = section(center, 1)
    e = np.linalg.norm(forward(start) - end)
    assert e < 1e-9
    Om = np.block([[np.zeros((4, 4)), np.eye(4)], [-np.eye(4), np.zeros((4, 4))]])
    h = 4e-5

    def diff(v):
        return (forward(start + v) - forward(start - v)) / 2

    J = np.array([(8 * diff(h * v) - diff(2 * h * v)) / (6 * h) for v in np.eye(8)]).T
    f = np.linalg.norm(J.T @ Om @ J - Om)
    print("order", k, "re-entry difference", e, "symplectic defect", f)
    assert f < 1e-5


if __name__ == "__main__":
    weyl()
    for k in (2, 3, 5):
        offaxis(k)
