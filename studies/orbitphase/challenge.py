# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0", "scipy==1.18.1"]
# ///
"""Finite review by damped Newton scaling, QR and a finite grid search."""

import os

for name in ("VECLIB_MAXIMUM_THREADS", "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[name] = "1"

import math

import numpy as np
import scipy.linalg as sl
from scipy.special import softmax


def weights(r, target):
    rows = math.ceil(math.fsum(target))
    q = np.asarray(target, dtype=float) * rows / math.fsum(target)
    base = 2 * np.outer(np.arange(rows), np.log(r))
    y = np.zeros(len(q))
    for _ in range(60):
        p = softmax(base + y, axis=1)
        gap = p.sum(axis=0) - q
        if max(abs(gap)) < 1e-11:
            assert np.max(abs(p.sum(axis=1) - 1)) < 1e-14
            return y, rows
        jac = np.diag(p.sum(axis=0)) - p.T @ p
        # Impose zero mean correction; the only null direction is constant.
        d = sl.solve(jac + np.ones_like(jac) / len(q), gap, assume_a="pos")
        size = 1.0
        while size > 1e-10:
            if sl.norm(softmax(base + y - size * d, axis=1).sum(axis=0) - q) < sl.norm(
                gap
            ):
                y -= size * d
                break
            size /= 2
        else:
            raise AssertionError("line search")
    raise AssertionError("Newton iteration")


def system(r, target):
    y, rows = weights(r, target)
    start = np.exp(0.5 * (y - np.max(y)))
    n = np.arange(rows)

    def rate(angles):
        # Explicit finite powers and orthogonal triangularization.
        z = r * np.exp(2j * np.pi * angles)
        a = (z[None, :] ** n[:, None]) * start
        a /= sl.norm(a, axis=1)[:, None]
        assert max(abs((abs(a) ** 2).sum(axis=0) - target)) < 2e-10
        _, tri = sl.qr(a, mode="economic", check_finite=False)
        s = sl.svd(tri, compute_uv=False, lapack_driver="gesvd")
        return (s[-1] ** 2) * len(r) / rows

    return rate


def main():
    golden = [0.864774, 0.855894, 0.859332]
    for m, reference in zip([32, 64, 128], golden):
        j = np.arange(1, m + 1)
        rate = system(np.sqrt(j / (j + 1)), np.full(m, 4.0))
        u = rate(np.remainder(j * 2 / (1 + np.sqrt(5)), 1))
        assert abs(u - reference) < 5.01e-7
        # Conjugation identifies a and m-a. Check one per pair.
        values = [(rate((j * a % m) / m), a) for a in range(1, m // 2, 2)]
        best, a = max(values)
        assert np.isclose(best, rate((-j * a % m) / m), rtol=1e-10)
        print(m, "golden", u, "best grid", best, "stride", a)
        if m == 128:
            rng = np.random.default_rng(20270101 + m * 100 + 4)
            rng.random((100, m))
            v = [rate(rng.permutation(j) / m) for _ in range(100)]
            assert abs(max(v) - 0.692199) < 5.01e-7
            assert abs(np.median(v) - 0.415911) < 5.01e-7
            print("shuffled", max(v), "reduction", 1 - math.sqrt(max(v) / u))
    # Noninteger exposures varying within tied groups, then intentionally
    # duplicate the angles within a tied group to destroy identifiability.
    for n in [4, 8, 16, 32, 64]:
        j = np.arange(n)
        r = np.sqrt(1 - 1 / (2 + j // 2))
        q = 2.0 + np.where(j % 2, 0.375, -0.375)
        rate = system(r, q)
        ok = rate((j * (math.sqrt(5) - 1) / 2) % 1)
        bad = rate((j // 2) / n)
        assert ok > 1e-4 and bad < 1e-21
        y, total = weights(r, q * 0.9123)
        assert total == math.ceil(math.fsum(q * 0.9123))
        assert max(abs(y[1::2] - y[::2] - np.log(q[1] / q[0]))) < 1e-8
    print("five unequal-exposure and failure tests passed")


if __name__ == "__main__":
    main()
