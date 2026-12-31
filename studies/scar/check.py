# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy>=2,<3","scipy>=1.13,<2","threadpoolctl>=3,<4"]
# ///
"""Build the full 3^N spin model and propagate the exact tangent columns."""

from functools import reduce
from math import log, pi, sin, sqrt

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import expm_multiply
from threadpoolctl import threadpool_limits

spin_x = np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]]) / sqrt(2)
spin_y = np.array([[0, 1, 0], [-1, 0, 1], [0, -1, 0]]) * (1j / sqrt(2))
spin_z = np.diag([-1, 0, 1])
zero = np.array([0.0, 1.0, 0.0])
p0 = np.diag(zero)


def network(n):
    def local(ops):
        return reduce(
            lambda a, b: sparse.kron(a, b, format="csr"),
            [sparse.csr_matrix(ops.get(i, np.eye(3))) for i in range(n)],
        )

    h = 0
    m = 0
    for i in range(n):
        j = (i + 1) % n
        h += (
            local({i: spin_x, j: spin_x})
            + local({i: spin_y, j: spin_y})
            + local({i: p0, j: spin_x})
        )
        m += local({i: spin_z})
    assert np.max(np.abs(h.imag.data), initial=0) < 1e-15
    return h.real.tocsr(), m.diagonal()


def frame(n):
    phi = [np.array([1.0, 0.0, (-1.0) ** i]) / sqrt(2) for i in range(n)]
    tangent = []
    for plane in (0, 1):
        for i in range(n):
            states = phi[:]
            states[i] = zero if plane else phi[(i + 1) % n]
            tangent.append(reduce(np.kron, states))
    q = np.stack(tangent, axis=1)
    u = np.zeros((2 * n, 2 * n - 1), complex)
    u[:n, : n - 1] = np.fft.fft(np.eye(n), norm="ortho")[:, 1:]
    u[n:, n - 1 :] = np.eye(n)
    return phi, q, u


def local_check(n, h, m, phi, q):
    vec = reduce(np.kron, phi)
    for t in (0.0, 0.4, 2.0, -1.2):
        phase = np.exp(1j * m * t)
        assert np.linalg.norm(h @ (phase * vec)) < 1e-12
        y = h @ (phase[:, None] * q)
        assert np.linalg.norm((phase[:, None] * q).conj().T @ y) < 1e-12
        b = np.zeros((n, 2 * n), complex)
        for j in range(n):
            k = (j + 1) % n
            b[j, j] = -((-1) ** j)
            b[j, k] = (-1) ** j
            b[j, n + j] = (np.exp(-1j * t) + (-1) ** k * np.exp(1j * t)) / 2
        gram = b.conj().T @ b + np.diag([0] * n + [2] * n)
        assert np.linalg.norm(y.conj().T @ y - gram) < 1e-11


def finite_difference(n, h, m, phi, q, u):
    t = 0.31
    tau = 0.11
    # Alternating single-site maximization near the exact product orbit.
    x = u[:, 0] + 0.3 * u[:, n + 1]
    small = 1.0e-5
    states = [a + small * (x[j] * phi[(j + 1) % n] + x[n + j] * zero) for j, a in enumerate(phi)]
    trial = reduce(np.kron, states)
    W = np.exp(1j * t * m)
    V = np.exp(-1j * (t + tau) * m)
    evolution = (-1j * tau) * (h - sparse.diags(m))
    target = V * expm_multiply(evolution, W * trial)
    exact = q.T @ (V * expm_multiply(evolution, W * (q @ x)))
    current = [a.astype(complex) for a in phi]
    for _ in range(6):
        for i in range(n):
            z = target.reshape([3] * n)
            for j in reversed(range(n)):
                if j != i:
                    z = np.tensordot(z, current[j].conj(), axes=(j, 0))
            current[i] = z / np.linalg.norm(z)
    approx = reduce(np.kron, current)
    approx /= np.vdot(reduce(np.kron, phi), approx)
    err = np.linalg.norm(q.T @ approx / small - exact)
    print(f"N={n} local product derivative difference {err:.2e}")
    assert err < 3 * small


def times(n, h, m, q, u, tau):
    # Compress the *full* laboratory-frame propagator by magnetization
    # sectors. This makes many successive rotations affordable.
    d = 2 * n - 1
    cut = q @ u
    levels = np.unique(m)
    inc = np.concatenate([cut * (m == a)[:, None] for a in levels], axis=1)
    ev = (-1j * tau) * (h - sparse.diags(m))
    out = expm_multiply(ev, inc)
    mat = (inc.conj().T @ out).reshape(len(levels), d, len(levels), d)
    pieces = np.zeros((4 * n + 1, d, d), complex)
    for i, a in enumerate(levels):
        for j, b in enumerate(levels):
            pieces[int(b - a) + 2 * n] += np.exp(-1j * tau * a) * mat[i, :, j, :]
    gap = 4 * sin(pi / n) ** 2
    center = 2 * log(2) / (tau * tau * gap)
    series = np.ones(4 * n + 1, complex)
    multiplier = np.exp(1j * tau * np.arange(-2 * n, 2 * n + 1))
    block = np.eye(d)
    eig = np.r_[4 * np.sin(pi * np.arange(1, n) / n) ** 2, np.repeat(2.5, n)]
    half = 0
    max_error = 0.0
    for k in range(1, round(center * 2) + 1):
        step = (series @ pieces.reshape(4 * n + 1, -1)).reshape(d, d)
        if k == 1:
            assert np.linalg.svd(step, compute_uv=False)[0] < 1
        block = step @ block
        series *= multiplier
        approx = np.diag(np.exp(-0.5 * tau * tau * k * eig))
        max_error = max(max_error, np.linalg.norm(block - approx, ord=2))
        if not half and np.linalg.norm(block, ord=2) <= 0.5:
            half = k
    assert half > 0 and abs(half - center) < 0.1 * center + 2
    print(
        f"N={n} step {tau:.4f}, observed {half:5d}, leading {center:9.2f}, maximum sampled operator error {max_error:.5f}"
    )
    return max_error


def run():
    for n in (4, 6):
        h, m = network(n)
        phi, q, u = frame(n)
        local_check(n, h, m, phi, q)
        finite_difference(n, h, m, phi, q, u)
        errors = [times(n, h, m, q, u, s) for s in (0.10, 0.05, 0.025, 0.0125)]
        assert errors[-1] < 0.25 * errors[0] and errors[-1] < 0.02


if __name__ == "__main__":
    with threadpool_limits(limits=1):
        run()
