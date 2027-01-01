# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0", "scipy==1.18.1"]
# ///
"""End-to-end stress test on a three-type market.

The center has a nested logit choice law, with a single two-partner nest
and a separate single option. Each partner type has a Gaussian binary law.
The two recorded entries may have small bounded errors in population units.
The fitting stage does not call the equilibrium solver or the true laws.
"""

import numpy as np
from scipy.interpolate import RegularGridInterpolator
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from scipy.special import expit, ndtr, ndtri, softmax

PHI = np.array([0.047, -0.073])
SD = np.array([1 / (2 * ndtri(0.75)), 0.63])
S, K = 0.54, 0.78


def forward(c):
    # Clearing in center-mass units via damped two-dimensional Newton steps.
    u = np.zeros_like(c)
    for _ in range(40):
        y = u / (K * S)
        w = softmax(y, axis=1)
        p = expit(K * np.logaddexp(y[:, 0], y[:, 1]))
        m = p[:, None] * w
        z = (PHI - u) / SD
        f = m - c * ndtr(z)
        if np.max(abs(f)) < 2e-12:
            return m
        diag = m / (K * S) + c * np.exp(-z * z / 2) / (SD * np.sqrt(2 * np.pi))
        coeff = p * ((1 - p) / S - 1 / (S * K))
        a, b = (diag + coeff[:, None] * w * w).T
        d = coeff * w[:, 0] * w[:, 1]
        dx = (b * f[:, 0] - d * f[:, 1]) / (a * b - d * d)
        dy = (a * f[:, 1] - d * f[:, 0]) / (a * b - d * d)
        v = np.column_stack((dx, dy))
        u -= v / np.maximum(1, np.max(abs(v), axis=1)[:, None] / 0.35)
    raise AssertionError("clearing failed")


def markets(n, epsilon):
    rng = np.random.default_rng(713 + n)

    def measured(c):
        mu = forward(c)
        masses = 1 + c.sum(1)
        noise = rng.uniform(-epsilon, epsilon, size=c.shape) * masses[:, None]
        assert np.all(np.abs(noise / masses[:, None]) <= epsilon)
        return c, mu + noise

    # A fixed logarithmic design, independent of the equilibrium responses.
    x = np.geomspace(0.003, 8, 10 * n + 1)
    main = measured(np.array(np.meshgrid(x, x)).reshape(2, -1).T)
    c = np.full((20 * n + 1, 2), 1 / (20 * n) ** 2)
    c[:, 0] = np.linspace(0.5, 2, len(c))
    return main, [measured(c), measured(c[:, ::-1])]


def estimate(main, singles, n):
    t = np.linspace(0.125, 0.875, n + 1)
    c, mu = main
    grid = np.stack(np.meshgrid(t, t, indexing="ij"), axis=-1)
    _, where = cKDTree(1 - mu / c).query(grid, p=np.inf)
    y = mu[where]
    # Anchoring rectangles at the low corner suffices for a constant-factor
    # residual by inclusion-exclusion. Use trapezoids on all four sides.
    p = (y[:-1, :, 0] + y[1:, :, 0]) / 2
    q = (y[:, :-1, 1] + y[:, 1:, 1]) / 2
    rows = []
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            a = np.zeros(2 * n + 1)
            a[:i] = p[:i, 0] - p[:i, j]
            a[n : n + j] = q[i, :j] - q[0, :j]
            rows.extend((a, -a))
    matrix = np.array(rows)
    matrix[:, -1] = -1
    norm = np.zeros(2 * n + 1)
    norm[n // 6 : 5 * n // 6] = 1
    objective = np.zeros(2 * n + 1)
    objective[-1] = 1
    result = linprog(
        objective,
        A_ub=matrix,
        b_ub=np.zeros(len(matrix)),
        A_eq=[norm],
        b_eq=[1],
        bounds=[(0.05 / n, 12 / n)] * (2 * n) + [(0, None)],
    )
    assert result.success
    quant = np.pad(result.x[:-1].reshape(2, n).cumsum(1), ((0, 0), (1, 0)))
    quant -= quant[:, [n // 2]]
    fitted = np.empty(2)
    for j, (c, m) in enumerate(singles):
        i = np.argmin(abs(m[:, j] - 0.5))
        fitted[j] = -np.interp(1 - m[i, j] / c[i, j], t, quant[j])
    z = np.linspace(-0.125, 0.125, 17)
    xx, yy = [np.interp(-z, fitted[j] + quant[j], t) for j in (0, 1)]
    raw = RegularGridInterpolator((t, t), 1 - y.sum(2))(
        np.stack(np.meshgrid(xx, yy, indexing="ij"), axis=-1)
    )
    # Project onto genuine bivariate CDFs by requiring nonnegative
    # rectangular masses, including the margins at the lower edges.
    dim = len(z)
    diff = np.eye(dim) - np.eye(dim, k=-1)
    mass = np.kron(diff, diff)
    w = np.eye(dim**2)
    A = np.vstack((w, -w, -mass))
    A = np.column_stack((A, np.repeat([-1.0, -1.0, 0.0], dim**2)))
    b = np.concatenate((raw.ravel(), -raw.ravel(), np.zeros(dim**2)))
    result = linprog(
        np.eye(1, len(b) // 3 + 1, dim**2).ravel(), A_ub=A, b_ub=b, bounds=(0, 1)
    )
    assert result.success
    F = result.x[:-1]
    assert (mass @ F).min() >= -1e-6
    return z, F.reshape(dim, dim), fitted, quant


def audit():
    for epsilon in (0.0, 2e-6):
        errors = []
        for n in (6, 12, 24, 36):
            main, leaves = markets(n, epsilon)
            z, F, est, q = estimate(main, leaves, n)
            X, Y = np.meshgrid(z, z)
            truth = expit(-K * np.logaddexp(-X / (K * S), -Y / (K * S)))
            trueq = SD[:, None] * ndtri(np.linspace(0.125, 0.875, n + 1))
            e = np.array(
                [np.max(abs(F - truth)), np.max(abs(est - PHI)), np.max(abs(q - trueq))]
            )
            print("mesh", n, "error bound", epsilon, "CDF, surplus, quantile errors", e)
            errors.append(e)
        assert np.all(errors[-1] < [0.02, 0.035, 0.08])
        assert np.max(errors[-1]) < np.max(errors[0])


if __name__ == "__main__":
    audit()
