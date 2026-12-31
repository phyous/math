# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0","scipy==1.18.1"]
# ///
"""Adversarial finite paths, a scalar integral operator and a design diagnostic."""

import os

for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[key] = "1"
from fractions import Fraction as Q
from itertools import product
from math import pi, sqrt

import numpy as np
from scipy.optimize import brentq


def paths():
    """All length-six products from five rational, noncommuting contractions."""
    # A perturbation of a common eigenbasis, its two reflections and a tilted projector.
    maps = [(1, 0, 1), (3, 1, 2), (3, -1, 2), (5, 3, 2), (1, -2, 1)]
    worst = 0
    n = 0
    v, w = Q(3, 5), Q(4, 5)
    for steps in product(maps, repeat=6):
        x, y = v, w
        budget = 0
        for a, b, d in steps:
            # M = outer((a,b),(a,b))/(d*(a^2+b^2))
            scale = d * (a * a + b * b)
            budget += (v * a + w * b) ** 2 / scale
            c = (a * x + b * y) / scale
            x, y = x - a * c, y - b * c
        D = 1 - v * x - w * y
        assert 0 <= D <= 2 * budget
        worst = max(worst, D / budget)
        n += 1
    print(f"{n} paths in exact arithmetic. Largest loss/budget = {float(worst):.8f}")
    assert n == 15625 and worst > 1


def scalar(step):
    """Directly propagate the first two moments, also constructing an invariant law."""
    p, b, h = 0.5, 0.9, 0.1
    ell, G = 2 * h / (1 - p * p), 2 * h / (1 - b * b)

    def drift(x):
        return 0.7 * x - 0.2 * np.log(np.cosh(x)) + 0.18

    def slope(x):
        return 0.7 - 0.2 * np.tanh(x)

    z = np.arange(-32 * step, 12 * step + 1, dtype=float) / step

    def kernel(x):
        gap = z - drift(x)
        w = np.exp(-(gap**2) / (4 * h)) / (step * sqrt(4 * pi * h))
        return w, w * gap * slope(x) / (2 * h)

    K, _ = kernel(z[:, None])
    assert np.max(abs(K.sum(axis=1) - 1)) < 1e-10
    pi0 = np.zeros_like(z)
    pi0[32 * step] = 1
    for _ in range(220):
        pi0 = pi0 @ K
    assert np.max(abs(pi0 @ K - pi0)) < 2e-14 and abs(pi0.sum() - 1) < 2e-12
    base = np.stack([z, z * z], axis=1)
    m_infty, s_infty = pi0 @ base
    assert ell < s_infty - m_infty**2 < G
    F = base
    out = []
    n = 0
    for t in range(1, 11):

        def value(x, table=F):
            return kernel(x)[0] @ table

        a = brentq(lambda x: value(x)[0] - m_infty, -4.0, 4.0)
        for x in [*np.linspace(-4, 4, 33), a]:
            k, dk = kernel(x)
            m, s = k @ F
            u, v = dk @ F
            assert p**t - 1e-10 <= u <= b**t + 1e-10
            c = v / (2 * u)
            weight = u / b**t
            delta = weight * (s_infty - s - 2 * c * (m_infty - m))
            assert weight * (s - 2 * c * m + c * c) <= G + 1e-10
            assert delta >= ell * (p**3 / b) ** t - 2e-12
            n += 1
        # The last start was chosen for agreement of the means.
        assert abs(m - m_infty) < 1e-12
        assert s_infty > s
        out.append((a, s_infty - s))
        F = K @ F
        # A coarser test with three distinct initial positions.
        points = np.array([-2.0, -0.25, 1.0])
        indices = np.round((points + 32) * step).astype(int)
        det = np.linalg.det(np.column_stack([np.ones(3), F[indices]]))
        assert det >= p ** (3 * t) * np.linalg.det(
            np.vander(points, 3, increasing=True)
        )
    print(
        f"mesh 1/{step}, {n} tangent tests. Stationary mean and variance "
        f"{m_infty:.8f}, {s_infty - m_infty * m_infty:.8f}"
    )
    return np.array(out)


def design():
    """Direct spectral counts and lower bound (5), no sampling of trajectories."""
    rng = np.random.default_rng(20261231)
    dims = (64, 128, 256, 512, 1024)
    for d in dims:
        U = rng.normal(size=(d, d)) / sqrt(d)
        y = d ** (-0.2) * 5 ** (-0.4)
        raw = np.linalg.eigvalsh(U.T @ U)
        f = np.mean(y * y / (raw + y * y))
        U /= np.linalg.norm(U, axis=1)[:, None]
        eig = np.linalg.eigvalsh(U.T @ U)
        gaps = 4 * eig / eig[-1]
        values = [
            np.sum(np.maximum(0.9 ** (2 * t) - 2 * gaps, 0) ** 2) for t in range(12)
        ]
        assert np.all(np.diff(values) <= 0) and values[0] > 0
        assert np.count_nonzero(raw <= 256 * y * y) >= d * y / 4
        print(
            f"d={d:4}, f/y={f / y:.5f}, S_0={values[0]:.4f}, "
            f"S_2={values[2]:.4f}, S_5={values[5]:.4f}"
        )


if __name__ == "__main__":
    paths()
    first = scalar(24)
    second = scalar(40)
    assert np.max(abs(first - second)) < 2e-10
    for t, (a, d) in enumerate(second, 1):
        print(f"step {t:2}, mean-matching start {a:.8f}, variance deficit {d:.8f}")
    design()
