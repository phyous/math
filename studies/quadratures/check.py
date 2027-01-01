# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.6.0"]
# ///
"""Finite checks of the complex interpolation and the real matrix multiplier."""

from itertools import product

import numpy as np
from numpy.polynomial.hermite_e import hermegauss

rng = np.random.default_rng(314159)


def normal(n):
    return rng.standard_normal(n) + 1j * rng.standard_normal(n)


def unitary(n):
    return np.linalg.qr(normal((n, n)))[0]


def rule(order, dimension):
    x, w = hermegauss(order)
    table = np.asarray(list(product(range(order), repeat=dimension)))
    return x[table], (w[table] / np.sqrt(2 * np.pi)).prod(axis=1)


def norm2(x):
    return np.sum(abs(x) ** 2)


def close(x, y):
    np.testing.assert_allclose(x, y, atol=2e-11, rtol=2e-11)


def gram():
    # A superposition of cubics (u^T z)^3. The subtraction of three
    # contractions is the terminating heat operator, including its sign.
    x, wx = rule(4, 2)
    zhat, wz = rule(4, 4)
    zhat = (zhat[:, :2] + 1j * zhat[:, 2:]) / np.sqrt(2)
    samples = 0
    for _ in range(12):
        c = normal(6) / 10
        b = normal((6, 2)) / 2

        def values(a, h, b=b, c=c):
            f = (a**3 - 3 * a * h) @ c
            v = (3 * (a * a - h) * c) @ b
            return np.column_stack([f, v])

        z = normal(2) / 3
        for t in [0.01, 0.49, 0.92, 1]:
            fz = values((z + np.sqrt(t) * zhat) @ b.T, 0)
            expected = (fz.conj().T * wz) @ fz
            for _ in range(6):
                u = unitary(2)
                a = z @ b.T + np.sqrt(t) * (x @ u) @ b.T
                h = t * ((b @ u.T) ** 2).sum(axis=1)
                fx = values(a, h)
                close((fx.conj().T * wx) @ fx, expected)
                samples += 1
    print("Cubic joint Gram matrices", samples)
    return samples


def derivative():
    # Affine complex polynomial. Integrate away a hidden coordinate
    # analytically, so the two densities are bounded away from zero.
    nodes, wt = rule(42, 3)
    g = (nodes[:, 0] + 1j * nodes[:, 1]) / np.sqrt(2)
    x = nodes[:, 2]
    residuals = []
    for a, c in [(0.16 + 0.13j, 0.55j), (-0.22j, -0.48 + 0.15j), (0.07 - 0.09j, 0.22)]:
        size = 1 - abs(c) ** 2
        hidden = size - abs(a) ** 2
        assert hidden > 0

        def estimates(t, a=a, c=c, hidden=hidden, size=size):
            b = c + np.sqrt((1 - t) * size) * g
            amp = b + np.sqrt(t) * a * x
            p = abs(amp) ** 2 + t * hidden
            m = abs(b) ** 2 + t * size
            close(wt @ p, 1)
            close(wt @ m, 1)
            ent = wt @ (p * np.log(p) - m * np.log(m))
            slope = wt @ (
                (2 * (amp.conj() * a).real ** 2 - size * abs(amp) ** 2) / p
                + size * abs(b) ** 2 / m
            )
            majorant = abs(a) ** 2 + wt @ (((b.conj() * a) ** 2).real / m)
            assert slope <= majorant + 1e-10
            return ent, slope

        for t in [0.67, 0.81, 0.92]:
            h = 0.00001
            fd = (estimates(t + h)[0] - estimates(t - h)[0]) / (2 * h)
            residuals.append(abs(fd - estimates(t)[1]))
    assert max(residuals) < 1e-8, residuals
    print(
        "Hidden coordinate entropy slopes",
        len(residuals),
        "max discrepancy",
        max(residuals),
    )


def support():
    # Several settings on the same three modes. Use a non-scalar
    # Hermitian penalty, then check the weighted conditional bound.
    n = 3
    eye = np.eye(n)
    zero = 0 * eye
    j = np.block([[zero, eye], [-eye, zero]])
    eig = np.linalg.eigvalsh
    tests = 0
    for _ in range(24):
        rows = []
        for k in [1, 3, 2, 1]:
            u = unitary(n)[:k]
            b = np.hstack([u.real, -u.imag])
            close(b @ j @ b.T, 0)
            close(b @ b.T, np.eye(k))
            rows.append((b, u, rng.uniform(0.1, 1.3)))
        t = sum(w * b.T @ b for b, u, w in rows)
        t0 = (t + j.T @ t @ j) / 2
        d, e = np.linalg.eigh(t - t0)
        h = t0 + (e * abs(d)) @ e.T
        close(h @ j, j @ h)
        k = h - t
        assert min(eig(k)) > -1e-12
        extra = e[:, d > 0] @ e[:, d > 0].T
        close(k @ extra, 0)
        assert min(eig((np.eye(6) + 1j * j) / 2 + extra)) > -1e-12
        # Neglecting the multiplier can fail even at a displaced vacuum.
        assert d[-1] > 1e-5 and e[:, -1] @ (t - t0) @ e[:, -1] > 1e-5
        for i in range(51):
            phi = normal(6)
            v = normal((6, n))
            if i==50:
                # Equality direction of H-T. Choose constant score so the
                # conditional Cauchy bound also attains equality.
                phi[:] = 0
                phi[0] = 1
                v[:] = 0
                v[0] = e[:n,-1] + 1j*e[n:,-1]
            mu = phi.conj() @ v
            upper = 0
            for b, u, w in rows:
                first = norm2(v @ u.T)
                second = np.sum((u @ mu) ** 2).real / norm2(phi)
                upper += w * (first + second)
            real = np.column_stack([v.real, v.imag])
            rhs = 2 * np.sum((real @ h) * real)
            assert upper <= rhs + 1e-9, "matrix penalty fails for the conditional slope"
            if i==50:
                assert abs(upper-rhs)<1e-9 and upper>0
            tests += 1
    print("Rotated readout comparisons", tests)


if __name__ == "__main__":
    assert gram() == 288
    derivative()
    support()
