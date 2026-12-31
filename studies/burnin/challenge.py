# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0"]
# ///
"""Independent checks for the covariance, dependent sector and dense-design estimates."""

import os

for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[key] = "1"
from math import pi, sqrt

import numpy as np


def drift_hessian(points, kind):
    # Both targets have Hessian in [I,3I].
    x, _y = points.T
    I = np.eye(2)
    if kind == "ridge":
        U = np.array([[0.8, 0.6], [0.6, 0.8]])
        c = 2 / 1.96
        t = np.tanh(2 * (points @ U.T - np.array([0.9, -0.3])))
        H = I + c * np.einsum("qi,jq,qk->jik", U, 1 - t * t, U)
        return points + (c / 2) * t @ U, H
    # Smooth, submodular in absolute coordinates but not radial.
    a = points * np.array([1.0, 2.0])
    s = np.sqrt(1 + (a * points).sum(axis=1))
    z = np.sqrt(1 + x * x)
    g = points + 0.55 * a / s[:, None]
    g[:, 0] += 0.9 * x / z
    H = I + 0.55 * (
        np.diag([1.0, 2.0]) / s[:, None, None]
        - np.einsum("mi,mj->mij", a, a) / s[:, None, None] ** 3
    )
    H[:, 0, 0] += 0.9 / z**3
    return g, H


def integrate(kind, N):
    # On a rectangular mesh contract the two independent conditional Gaussian
    # densities separately. Never force the joint stationary law to factor.
    h = 1 / 6
    p = 0.5
    b = 1 - h
    G = 2 * h / (1 - b * b)
    ell = 2 * h / (1 - p * p)
    nodes = np.linspace(-8.5, 8.5, N)
    points = np.stack(np.meshgrid(nodes, nodes, indexing="ij"), axis=-1).reshape(-1, 2)

    def values(a):
        grad, H = drift_hessian(a, kind)
        eig = np.linalg.eigvalsh(H)
        assert eig.min() >= 1 - 1e-12 and eig.max() <= 3 + 1e-12
        kernel = (
            (nodes[1] - nodes[0])
            / sqrt(4 * pi * h)
            * np.exp(-((nodes[:, None, None] - (a - h * grad)) ** 2) / (4 * h))
        )
        return (
            np.ascontiguousarray(kernel[:, :, 0]),
            np.ascontiguousarray(kernel[:, :, 1]),
            H,
        )

    l, r, H = values(points)

    def advance(w):
        wt = np.ravel((l * w[None, :]) @ r.T)
        assert abs(wt.sum() - 1) < 2e-10
        return wt / wt.sum()

    def start(a):
        a1, b1, _ = values(np.array([a], dtype=float))
        w = np.ravel(a1 @ b1.T)
        assert abs(w.sum() - 1) < 2e-10
        return w / w.sum()

    def moments(w):
        mean = w @ points
        z = points - mean
        return mean, z.T @ (z * w[:, None])

    ref = start([0.0, 0.0])
    for _ in range(320):
        new = advance(ref)
        if np.sum(abs(new - ref)) < 5e-14:
            break
        ref = new
    else:
        raise RuntimeError("stationary convergence")
    m, C = moments(ref)
    J = np.einsum("k,kij->ij", ref, H)
    # Use the smaller loss from M^2 <= eta M, valid for eta = h(beta-alpha)/b.
    eta = 2 * h / b
    gap = np.linalg.eigvalsh(
        C - G * (np.eye(2) - 4 * b / (1 + b) / (2 - eta) * (J - np.eye(2)))
    )
    assert gap[0] > 0 and np.linalg.eigvalsh(C)[-1] < G
    records = [*m, *C.ravel(), *J.ravel(), *gap]
    for x in [np.array([0.0, 0.0]), np.array([0.35, -0.08]), np.array([-1.0, 1.4])]:
        w = start(x)
        for t in range(1, 9):
            mean, cov = moments(w)
            trace_inner = np.trace(cov @ C) + 2 * sqrt(
                np.linalg.det(cov) * np.linalg.det(C)
            )
            bures2 = np.sum((m - mean) ** 2) + np.trace(C + cov) - 2 * sqrt(trace_inner)
            tv = 0.5 * np.sum(abs(w - ref))
            S = np.sum(
                np.maximum(0, b ** (2 * t) - 2 * np.linalg.eigvalsh(J - np.eye(2))) ** 2
            )
            assert bures2 >= G * S / 4 - 1.0e-12 and tv >= 1 - np.exp(-S / 32) - 1e-12
            if kind == "coupled":
                R = ell / G * (p**3 / b) ** t
                assert (
                    bures2 >= 2 * G * R * R / 16 - 1e-12
                    and tv >= 1 - np.exp(-2 * R * R / 128) - 1e-12
                )
                assert np.linalg.norm(mean) >= p**t * np.linalg.norm(x) - 1.0e-12
                if not x.any():
                    assert np.trace(C - cov) >= p ** (2 * t) * np.trace(C) - 2e-12
            records.extend([tv, bures2, S])
            w = advance(w)
    print(kind, N, "stationary mean", m, "covariance slack", gap)
    return np.array(records)


def spectrum():
    # Orthogonal reduction of a square iid Gaussian matrix gives a lower
    # bidiagonal matrix with independent chi entries. Work with B B^T.
    # The resolvent trace is a derivative of log det, evaluated by LDL.
    rng = np.random.default_rng(6271)
    for d in (64, 2048, 8192, 32768):
        diag = rng.chisquare(np.arange(d, 0, -1)) / d
        low = rng.chisquare(np.arange(d - 1, 0, -1)) / d

        def sturm(x, diag=diag, d=d, low=low):
            z = x
            f = 1.0
            q = diag[0] + z
            n = int(q < 0)
            g = f / q
            for i in range(1, d):
                f = 1 + low[i - 1] * diag[i - 1] * f / q**2
                z = x + low[i - 1] * z / q
                q = diag[i] + z
                g += f / q
                n += int(q < 0)
            return n, g

        for k in (5.0, d, d**1.5):
            y = d ** (-0.2) * k ** (-0.4)
            n, _ = sturm(-256 * y * y)
            f = sturm(y * y)[1] * y / d
            g = sturm(256 * y * y)[1] * 16 * y / d
            if d == 64:
                a = np.diag(np.sqrt(diag)) + np.diag(np.sqrt(low), -1)
                eig = np.linalg.eigvalsh(a @ a.T)
                assert n == np.count_nonzero(eig < 256 * y * y)
                assert abs(f - (y / (eig + y * y)).mean()) < 1.0e-9
            print(
                "design",
                d,
                f"kappa {k:.2g}",
                f"f/y {f:.6f}",
                f"f16/(16y) {g:.6f}",
                f"count /(dy) {n / (d * y):.6f}",
            )
            # Deterministic implication, separate from these random events.
            assert n / (d * y) >= f - g / 8 - 1.0e-10
            if d >= 2048:
                assert f > 0.5 and g < 2 and n >= d * y / 4


def alternating():
    # Exact rational vectors at small alternating angles, testing the
    # optimal factor 2/(2-theta) for the deterministic matrix inequality.
    from fractions import Fraction as F

    a = F(1, 4096)
    for theta in (F(1, 4), F(1, 2)):
        x, y = F(1), F(0)
        n = 450
        for j in range(n):
            u = a * (-1) ** j
            t = theta * (u * x + y) / (1 + a * a)
            x, y = x - t * u, y - t
        ratio = (1 - x) / (n * theta * a * a / (1 + a * a))
        bound = 2 / (2 - theta)
        assert 0 < bound - ratio < F(1, 300)
        print(
            "alternating theta",
            str(theta),
            "loss/budget",
            float(ratio),
            "limit",
            float(bound),
        )


if __name__ == "__main__":
    alternating()
    for target in ("ridge", "coupled"):
        a = integrate(target, 89)
        z = integrate(target, 111)
        err = np.abs(a - z)
        assert max(err[:12]) < 1.0e-8 and max(err[13::3]) < 1.0e-8
        print(
            "grid discrepancies, all moments",
            max(max(err[:12]), max(err[13::3])),
            "TV",
            max(err[12::3]),
        )
    spectrum()
