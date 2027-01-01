# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0", "scipy==1.18.1"]
# ///
"""Independent two-dimensional vorticity Galerkin test of (13), plus exact frame checks."""

from fractions import Fraction as F
from itertools import product
from math import sqrt, log

import numpy as np
from scipy.integrate import solve_ivp


def exact_frame():
    # Resolve a symmetric stress (a,d,f;b,e;c) into the nine
    # rational directions through signed orthogonalization.
    pairs = [(0, 1), (0, 2), (1, 2)]
    axes = [[int(i == j) for j in range(3)] for i in range(3)]
    dirs = axes + [
        [F(3 * (i == k) + s * 4 * (j == k), 5) for k in range(3)]
        for i, j in pairs
        for s in (-1, 1)
    ]
    assert all(sum(x * x for x in v) == 1 for v in dirs)
    trials = 0
    for a, b, c, d, e, f in product((-1, 0, 1), repeat=6):
        S = [[a, d, e], [d, b, f], [e, f, c]]
        # Resolve S+7I. Each original coefficient is bounded by 1.
        amps = []
        for i, j in pairs:
            for s in (-1, 1):
                amps.append(2 + s * F(25, 24) * S[i][j])
        diag = [
            S[k][k] + 7 - sum(w * v[k] ** 2 for w, v in zip(amps, dirs[3:]))
            for k in range(3)
        ]
        w = diag + amps
        assert min(w) > 0
        for i, j in product(range(3), repeat=2):
            assert sum(z * v[i] * v[j] for z, v in zip(w, dirs)) == S[i][j] + 7 * (
                i == j
            )
        trials += 1
    print("exact positive frame reconstructions", trials)


def lattice(m, radius, tol):
    # Frequencies ell*(3m,4m)+j*(1,0). Horizontal vorticity
    # is autonomous because all waves are independent of x_3.
    N = 5 * m
    idx = {
        (ell, j): i
        for i, (ell, j) in enumerate(
            (v for v in product(range(-radius, radius + 1), repeat=2) if v != (0, 0))
        )
    }
    freq = np.array([(3 * m * ell + j, 4 * m * ell) for ell, j in idx], dtype=float)
    sq = (freq**2).sum(axis=1)
    omega = np.zeros(len(freq))
    for j, a in [(0, 1.0), (1, -25 / 12)]:
        v = freq[idx[(1, j)]]
        norm = sqrt(v @ v)
        # Projection of (e_3+i n cross e_3)/sqrt(2) onto the
        # positive curl line at v. Omega is |v| times vertical speed.
        vertical = N * a * (1 + v @ np.array([0.6, 0.8]) / norm) / (2 * sqrt(2))
        omega[idx[(1, j)]] = omega[idx[(-1, -j)]] = norm * vertical
    # Ordered pairs for the exact truncated horizontal convolution.
    triples = []
    for (l, j), p in idx.items():
        for (h, i), q in idx.items():
            k = idx.get((l + h, j + i))
            if k is not None and l * i != j * h:
                triples.append((p, q, k))
    p, q, k = np.array(triples).T
    # Symmetrize to avoid a numerical high-high cancellation.
    det = freq[p, 0] * freq[q, 1] - freq[p, 1] * freq[q, 0]
    coeff = det * (sq[p] - sq[q]) / (2 * N * N * sq[p] * sq[q])

    def nonlin(y):
        return np.bincount(k, coeff * y[p] * y[q], minlength=len(y))

    def fun(t, y):
        return nonlin(y) - sq * y / (N * N)

    # Test the inviscid quadratic invariants away from launch.
    rng = np.random.default_rng(17)
    z = rng.normal(size=len(freq))
    z = z + z[::-1]
    assert np.array_equal(freq, -freq[::-1])
    dz = nonlin(z)
    assert abs(z @ dz) < 5e-12 and abs((z / sq) @ dz) < 5e-12
    end = 4 * log(N)
    sol = solve_ivp(
        fun, (0, end), omega, method="DOP853", rtol=tol, atol=tol * 1e-2, t_eval=[end]
    )
    assert sol.success
    y = sol.y[:, -1]
    amp = 2 * y[idx[(0, 1)]]
    # Exact Duhamel output at q with both inputs replaced by heat flows.
    decay = (sq[idx[(1, 0)]] + sq[idx[(1, 1)]]) / (N * N)
    heat = (
        2
        * nonlin(omega)[idx[(0, 1)]]
        * (np.exp(-end / (N * N)) - np.exp(-end * decay))
        / (decay - 1 / (N * N))
    )
    assert np.max(np.abs(y - y[::-1])) < 1e-8
    return amp, heat


if __name__ == "__main__":
    exact_frame()
    err = []
    difference = []
    print("N,low-mode amplitude,first Duhamel term")
    for m in [2, 4, 8, 16, 32, 64, 128, 256]:
        a, b = lattice(m, 4, 3e-9)
        x, y = lattice(m, 6, 3e-11)
        print(f"{5 * m},{x:.11f},{y:.11f}")
        assert y == b
        difference.append(abs(a - x))
        err.append(abs(x - 1))
    assert all(x > y for x, y in zip(err, err[1:]))
    assert err[-1] < 0.00031
    print("largest resolution difference", max(difference))
    assert max(difference) < 1.0e-8
