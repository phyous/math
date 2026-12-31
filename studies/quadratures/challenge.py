# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.6.0"]
# ///
"""Independent conditional variance & below-threshold Gaussian channel checks."""

import numpy as np
from numpy.linalg import det, eigvalsh, inv

r = np.random.default_rng(81012)


def close(x, y):
    np.testing.assert_allclose(x, y, rtol=1e-11, atol=1e-11)


def square(x):
    return np.abs(x) ** 2


def norm(x):
    return square(x).sum(-1)


def iid(shape):
    return r.normal(size=shape) + 1j * r.normal(size=shape)


def pair(weight, x):
    return (np.outer(weight, weight) * square(x[:, None] - x[None, :])).sum() / 2


def test_loss(n, k):
    # Each Monte Carlo point has three independent observed samples, five hidden ones.
    # Arbitrary gradients test only one interpolation stage's pointwise algebra.
    a = iid((3, 5))
    v = iid((3, 5, n))
    U = np.linalg.qr(iid((n, n)))[0]
    u = v @ U.T
    p = square(a).sum(axis=1)
    m = p.sum()
    d = (v * a.conj()[:, :, None]).sum(axis=1)
    mu = d.sum(axis=0)
    t = d @ U.T
    z = U @ mu
    slope = ((2 * norm(t[:, :k].real) - norm(d)) / p).sum() + norm(mu) / m
    bound = norm(u[:, :, :k]).sum() + ((z[:k] ** 2).real).sum() / m
    im = re = extra = 0.0
    for i in range(k):
        ratio = u[:, :, i] / a
        im += pair(square(a).ravel(), ratio.imag.ravel()) / m
        re += sum(pair(square(a[j]), ratio[j].real) / p[j] for j in range(len(p)))
        extra += pair(p, t[:, i].imag / p) / m
    extra += sum(pair(p, t[:, i] / p) / m for i in range(k, n))
    close(bound - slope, im + re + extra)
    assert min(im, re, extra) > 0


def gauss():
    # L=I. beta=diag(A,B), B>=A, and V=I/2+excess on q coordinates only.
    J = np.kron([[0, 1], [-1, 0]], np.eye(2))
    I = np.eye(4)
    A = np.diag([0.05, 0.25])
    B = np.diag([6.0, 2.0])
    beta = np.block([[A, 0 * A], [0 * A, B]])
    G = np.array([[0.8, 0.31], [0.31, 0.48]])
    V = I / 2
    V[:2, :2] += G
    assert min(eigvalsh(2 * beta + 1j * J)) > 0
    assert min(eigvalsh(2 * V + 1j * J)) > 0
    C = np.linalg.cholesky(2 * beta + 1j * J)
    L = np.hstack((C.real, C.imag))
    Ja = np.kron([[0, 1], [-1, 0]], I)
    close(J + L @ Ja @ L.T, 0)
    close(L @ L.T / 2, beta)
    H = np.diag(np.tile(1 / np.diag(A + np.eye(2) / 2), 2))
    T = inv(I / 2 + beta)
    assert min(eigvalsh(H - T)) >= 0
    close((H - T) @ (V - I / 2), 0)
    close(J @ H, H @ J)
    sq = np.sqrt(np.diag(B) / np.diag(A))
    Wfree = np.diag(np.r_[1 / sq, sq]) / 2
    assert min(eigvalsh(V - Wfree)) < -0.5
    assert det(Wfree + beta) < 0.97 * det(I / 2 + beta)
    # Sample pure states close to the active boundary, with nonzero q-p cross terms.
    valid = 0
    for _ in range(2000):
        x = r.normal(size=(2, 2))
        p = np.eye(2) / 2 - 0.02 * x @ x.T
        if min(eigvalsh(p)) <= 0.25:
            continue
        h = r.normal(size=(2, 2))
        h = 0.02 * (h + h.T)
        w = np.block([[inv(p) / 4 + h @ p @ h, h @ p], [p @ h, p]])
        if min(eigvalsh(V - w)) <= 0:
            continue
        close(w @ J @ w, J / 4)
        bound = det(p + B) * det(A + inv(p) / 4)
        assert det(w + beta) >= bound - 1e-9 >= det(I / 2 + beta) - 1e-9
        valid += 1
    assert valid > 500
    print(
        "feasible pure perturbations",
        valid,
        "rate",
        np.log(det(V + beta) / det(I / 2 + beta)) / 2,
    )


if __name__ == "__main__":
    for _ in range(100):
        for n, k in [(2, 1), (4, 4), (4, 2), (7, 5)]:
            test_loss(n, k)
    print("variance equalities", 400)
    gauss()
