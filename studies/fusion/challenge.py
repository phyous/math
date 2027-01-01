# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0"]
# ///
"""Compare a fully explicit Fock expansion with qutrit determinant and filter formulas."""

from itertools import combinations_with_replacement, permutations
from math import factorial, prod

import numpy as np
from numpy.linalg import norm, svd


def test(Q, d):
    modes = len(Q)
    assert norm(Q.conj().T @ Q - np.eye(2 * d + 1)) < 1e-10
    X, Y, z = Q[:, :d], Q[:, d : 2 * d], Q[:, 2 * d]
    p = alt = P = P0 = 0.0
    for S in combinations_with_replacement(range(modes), 3):
        fac = np.sqrt(prod(factorial(S.count(i)) for i in set(S)))
        C = np.zeros((d, d), complex)
        F = C.copy()
        for i, j, k in permutations(S):
            A = np.outer(X[i], Y[j]) * z[k] / d
            C += A / fac
            F += A * np.sign((j - i) * (k - j) * (k - i))
        p += norm(C) ** 2
        alt += norm(F) ** 2
        L = svd(C, compute_uv=False)[:3]
        assert norm(F) ** 2 + 1e-12 >= 6 * L[-1] ** 2
        if len(set(S)) < 3:
            assert L[-1] < 1e-11
        P += 3 * L[-1] ** 2
        if L[0] - L[-1] < 1e-11:
            P0 += norm(C) ** 2
    assert abs(p - 1) + abs(alt - 1) < 1e-10
    assert P <= 0.5 + 1e-12
    return P, P0


def construction(d, alt=False):
    if alt:
        k = d // 3
        rows = k * 3
        K = np.ones((3, 3)) - np.eye(3)
        x = np.zeros((rows, d))
        x[:, :3] = np.repeat(np.linalg.inv(K) / np.sqrt(k), k, axis=0)
        W = np.eye(d) - x.T @ x
        e, v = np.linalg.eigh(W)
        residual = (v * np.sqrt(np.maximum(e, 0))) @ v.T
        mix = (
            np.array([[1, 1, 1, 1], [1, 1, -1, -1], [1, -1, 1, -1], [1, -1, -1, 1]]) / 2
        )
    else:
        rows = d
        x = np.eye(d)
        mix = np.exp(np.multiply.outer(range(3), range(3)) * 2j * np.pi / 3) / np.sqrt(
            3
        )
    Q = np.zeros((rows, len(mix), 2 * d + 1), complex)
    Q[:, 0, :d] = x
    Q[:, 1, d : 2 * d] = np.eye(d)[:rows, :]
    Q[:, 2, 2 * d] = 1 / np.sqrt(rows)
    Q = (mix @ Q).reshape(-1, 2 * d + 1)
    if alt:
        extra = np.zeros((2 * d - rows, 2 * d + 1))
        extra[:d, :d] = residual
        extra[d:, d + rows : 2 * d] = np.eye(d - rows)
        Q = np.vstack([Q, extra])
    return Q


rng = np.random.default_rng(5951)
for d in (3, 4, 6):
    A = rng.normal(size=(2 * d + 3, 2 * d + 1)) + 1j * rng.normal(
        size=(2 * d + 3, 2 * d + 1)
    )
    print(d, "irregular", test(np.linalg.qr(A)[0], d))
    P, P0 = test(construction(d), d)
    assert abs(P - (d - 1) * (d - 2) / (2 * d * d)) < 1e-10 and P0 < 1e-10
    print(d, "Fourier", P, P0)
    P, P0 = test(construction(d, True), d)
    assert P0 + 1e-10 >= (d // 3) / (4 * d * d)
    print(d, "Hadamard", P, P0)
