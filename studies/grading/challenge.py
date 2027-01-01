# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.6.0"]
# ///
"""Small n matrix challenge for the grading identities. Uses weighted monomial QR."""

import itertools

import numpy as np

rng = np.random.default_rng(8125)
err = 0.0


def verify(x, y):
    global err
    a = np.max(np.abs(x - y))
    assert a < 1e-9, (x, y)
    err = max(err, a)


def run(n, d):
    strings = np.array(list(itertools.product((-1, 1), repeat=n)))
    N = len(strings)
    V = np.array(
        [
            np.prod(strings[:, ix], axis=1)
            for k in range(n + 1)
            for ix in itertools.combinations(range(n), k)
        ]
    ).T
    degrees = np.sort(np.sum(strings > 0, axis=1))
    lam = np.maximum((n - d) / 2 - degrees, 0)
    val = V @ (rng.standard_normal(N) * (degrees <= d))
    f = np.sign(val)
    h = f * np.prod(strings, axis=1)
    Q = np.linalg.qr(np.sqrt(np.abs(val))[:, None] * V)[0]
    Y = (Q * lam) @ Q.T
    K = 2 * Y * (1 - np.outer(h, h))
    e, Z = np.linalg.eigh(K)
    diag = 2 * np.rint(e / 2)
    k0 = n - 2 * degrees
    verify(diag, np.sort(np.maximum(np.abs(k0) - d, 0) * np.sign(k0)))
    slope = rng.uniform(-1, 1, n + 2)
    primitive = np.r_[0, np.cumsum(slope[1:] + slope[:-1])]
    j = np.abs(diag.astype(int)) // 2
    F = (Z * (primitive[j] * np.sign(diag))) @ Z.T
    A = (Z * slope[j]) @ Z.T
    tau = lambda x: np.trace(x) / N
    norm2 = lambda x: np.sum(x * x) / N
    dist = (n - strings @ strings.T) // 2
    P0 = (Z * (j % 2)) @ Z.T
    V = n - 1 - 2 * np.sum(strings[:, :-1] > 0, axis=1)
    S = n * np.mean(np.abs(V) < d)
    verify(n * tau(A) - tau(K @ F), S * slope[0] + d * np.mean(primitive[j]))
    total = np.zeros_like(F)
    D = U = comm = DI = AS = 0.0
    X2 = LX2 = 0.0
    for i, X in enumerate(strings.T):
        diff = X[:, None] != X
        R = K * diff
        T = R / np.maximum(dist, 1)
        defect = np.eye(N) - R @ R
        verify(K @ defect, defect @ K)
        D += tau(defect)
        U += tau(P0 @ defect)
        comm += norm2(K @ R - R @ K)
        verify(F * diff, (R @ A + A * np.outer(X, X) @ R) / 2)
        total += T @ (R @ A + A @ R) / 2
        L = (f != f[np.arange(N) ^ (1 << (n - 1 - i))]).astype(float)
        AS += np.mean(L)
        DI += np.diag(defect) @ (1 - L) / N
        aux = T - (1 - 2 * L[:, None] / 3) * R
        X2 += norm2(aux)
        LX2 += norm2(aux * L[:, None])
    verify(np.diag(total), np.diag(K @ F))
    verify(D - S, 2 * U)
    assert comm <= 4 * (D - S) + 1e-10
    slack = 1.5 * (n - tau(K @ K)) - S / 2 - AS
    tau0 = slack - (D - S) / 2 - DI
    assert X2 + 2 * LX2 <= 2 * tau0 / 3 + 1e-10
    assert X2 <= 2 * tau0 / 3 + 1e-10 and LX2 <= 2 * tau0 / 9 + 1e-10


cnt = 0
for n in range(1, 7):
    for d in range(n, 0, -2):
        for _ in range(24):
            run(n, d)
            cnt += 1
print("weighted gradings", cnt, "max residual", err)
