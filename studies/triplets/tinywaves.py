# /// script
# requires-python = ">=3.12"
# dependencies = ["python-flint==0.9.0","numpy==2.6.0"]
# ///
"""Compare ordered pairs against explicit 3^6-state complex vectors."""

import numpy as np
from flint import ctx
from itertools import product
import trial, polar, two


def run():
    n = 6
    ctx.prec = 224
    _, A, I, O = polar.operators()
    a = np.array([x.tolist() for x in A], float) / 512
    X = np.array([x.tolist() for x in O], float) / 2**20
    W = np.array(trial.ingredients()[1]["A"][0][0], float)[None, :, :] / 2**12
    P = np.array(list(product(range(3), repeat=n)))
    SZ = P.sum(axis=1) - n
    lower = np.diag([1.0, 1.0], 1)
    h = np.zeros((9, 9))
    for i, j, k, l in product(range(3), repeat=4):
        if i == k and j == l:
            h[3 * i + j, 3 * k + l] = (i - 1) * (j - 1)
        elif i + j == k + l and abs(i - k) == 1:
            h[3 * i + j, 3 * k + l] = 1

    def matrices(r, t, s, j):
        O = X if s < 2 else W
        coeff = np.array([(-1) ** a for a in range(3 - s)])
        basis = np.zeros((2, len(coeff), 3**n), complex)
        for k in range(3 - s):
            for i in range(n):
                for l in range(i + 1, n):
                    v = np.eye(26)
                    for b in range(n):
                        if b == i:
                            v = v @ O[k]
                        if b == l:
                            v = v @ O[2 - s - k]
                        v = v @ a[P[:, b]]
                    tr = np.trace(v, axis1=-2, axis2=-1)
                    for u, q in enumerate((r, t)):
                        f = (
                            (-1) ** (i + l)
                            * np.sin(np.pi * q * (l - i) / n)
                            * np.exp(1j * np.pi * j * (i + l + 2) / n)
                        )
                        basis[u, k] += f * tr
        # Bond n,1 is between two consecutive A tensors separated by I or insertion n.
        vec = coeff @ basis[0]
        other = coeff @ basis[1]

        def bond(psi):
            return (psi.reshape(-1, 9) @ h).reshape(-1)

        g = other.conj() @ vec
        hb = bond(other).conj() @ vec
        assert np.linalg.norm(vec * (SZ + s)) < 1e-12
        assert (
            np.linalg.norm(
                np.rollaxis(vec.reshape((3,) * n), -1).ravel()
                - vec * np.exp(-2j * np.pi * j / n)
            )
            < 1e-11
        )
        if s < 2:
            L = vec.reshape((3,) * n)
            Y = sum(
                np.moveaxis(np.tensordot(lower, L, axes=(1, u)), 0, u) for u in range(n)
            )
            assert np.linalg.norm(Y) < 1e-11
            f = np.array(
                [
                    [complex(x) for x in polar.ordered(n, j, r, t, s, k)]
                    for k in range(3 - s)
                ]
            )
            for k in range(3 - s):
                assert np.allclose(
                    f[k],
                    [
                        basis[1, 0].conj() @ basis[0, k],
                        bond(basis[1, 0]).conj() @ basis[0, k],
                    ],
                    atol=4e-13,
                    rtol=2e-10,
                ), (k, f[k], basis[1, 0].conj() @ basis[0, k])
            q = (3 - s) * (coeff @ f)
        else:
            v = np.array(two.run(n, j, r, t)) * 1.0e-20
            q = v[:2] + 1j * v[2:]
        print(s, j, r, t, g, hb, q, flush=True)
        assert np.allclose(q, [g, hb], atol=4e-13, rtol=2e-10)

    for s, j, r, t in [
        (2, 1, 2, 4),
        (1, 1, 1, 3),
        (0, 2, 1, 3),
        (0, 1, 2, 2),
        (1, 0, 2, 4),
        (2, 2, 1, 3),
    ]:
        matrices(r, t, s, j)


if __name__ == "__main__":
    run()
