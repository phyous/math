# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0", "scipy==1.18.1"]
# ///
"""Periodic spin-one checks in the ordinary Sz basis. Floating point only."""
import os
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
            "VECLIB_MAXIMUM_THREADS"):
    os.environ[key] = "1"

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh


def sector(n, weight, j2=0):
    # Enumerate Sz words as ternary numbers. Each ladder-pair move has
    # amplitude (sqrt(2) * sqrt(2))/2 = 1 on allowed inputs.
    powers = 3**np.arange(n)
    words = np.arange(3**n)
    words = words[((words[:, None]//powers)%3).sum(1) == n+weight]
    loc = np.zeros(3**n, dtype=int)
    loc[words] = np.arange(words.size)
    m = (words[:, None]//powers)%3 - 1
    diagonal = np.zeros(words.size)
    rows, cols, weights = [], [], []
    for r, j in ((1, 1), (2, j2)):
        if j == 0:
            continue
        diagonal += j*(m*np.roll(m, r, axis=1)).sum(1)
        for i in range(n):
            k = (i+r) % n
            a = np.flatnonzero((m[:, i] < 1) & (m[:, k] > -1))
            b = loc[words[a] + powers[i] - powers[k]]
            rows.extend([a, b])
            cols.extend([b, a])
            weights.extend([np.full(len(a), j)]*2)
    rows.append(loc[words])
    cols.append(loc[words])
    weights.append(diagonal)
    h = coo_matrix((np.concatenate(weights),
                    (np.concatenate(rows), np.concatenate(cols)))).tocsr()
    return h, words, loc, m


def grid(n, block):
    h, words, loc, m = block
    k = np.arange(len(words))
    # Keep smallest ternary representative of each orbit.
    step = loc[(words*3) % 3**n + words//3**(n-1)]
    orbit = [k]
    for _ in range(n-1):
        orbit.append(step[orbit[-1]])
    roots = np.flatnonzero(np.min(orbit, axis=0) == k)
    orb = np.array(orbit)[:, roots]
    period = n//(orb == roots[None, :]).sum(0)
    rng = np.random.default_rng(n)
    for j in range(1+n//2):
        keep = (period*j) % n == 0
        indices = orb[:, keep]
        if not indices.size:
            continue
        w = np.exp(-2j*np.pi*j*np.arange(n)/n)
        data = w[:, None] * np.sqrt(period[keep])[None, :]/n
        col = np.broadcast_to(np.arange(keep.sum()), data.shape)
        u = coo_matrix((data.ravel(), (indices.ravel(), col.ravel())),
                       (len(words), keep.sum())).tocsr()
        mat = u.conjugate().T @ h @ u
        if mat.shape[0] < 40:
            e, v = np.linalg.eigh(mat.toarray())
        else:
            e, v = eigsh(mat, k=2, which="SA", tol=1e-12,
                         v0=rng.standard_normal(keep.sum()))
        take = np.argsort(e)
        y = u @ v[:, take[0]]
        a = e[take[0]]
        assert abs(np.vdot(y, y)-1) < 2e-11, "orbit normalization"
        assert np.linalg.norm(h @ y - a*y) < 1e-9, "energy residual"
        # Check the sign against the expectation of the physical right shift.
        angle = 2*np.pi*j/n
        target = np.cos(angle) + 1j*np.sin(angle)
        assert abs(np.vdot(y[step], y)-target) < 2e-10, "shift residual"
        yield j, a, y

RAISE = np.sqrt(2.)
def run(n, j2=0):
    zero = sector(n, 0, j2)
    one = sector(n, 1, j2)
    _, e0, vac = next(grid(n, zero))
    rng = np.random.default_rng(n)
    glob = np.sort(eigsh(zero[0], k=3, which="SA", tol=1e-11,
                         return_eigenvectors=False,
                         v0=rng.standard_normal(len(vac))))
    assert abs(e0-glob[0]) < 1e-9, "ground momentum"
    probe = np.zeros(len(one[1]), complex)
    ok = zero[3][:, 0] < 1
    probe[one[2][zero[1][ok]+1]] = RAISE * vac[ok]
    assert abs(np.vdot(probe, probe)-4/3) < 1e-10, "spin normalization"
    levels = list(grid(n, one))
    j, e, psi = min(levels, key=lambda z: z[1])
    assert j == n//2, "nearest magnetic momentum"
    assert abs(e-glob[1]) < 1e-9, "first magnetic level"
    if n % 2 == 0:
        for vec, m in [(vac, zero[3]), (psi, one[3])]:
            s = vec * (-1.)**(m[:, 1::2].sum(1))
            assert abs(abs(s.sum())-abs(s).sum()) < 1e-8, "Marshall signs"
    intensity = n*abs(np.vdot(probe, psi))**2
    print(n, j2, j, e-e0, intensity, flush=True)
    return e-e0, intensity


# Frozen finite-ring examples, energy in units J1 and transverse weight
# with the L factor from the local spectral matrix. These are not bulk limits.
EXPECT = {
    (4, 0): (1.0000000000, 4.0000000000),
    (5, 0): (0.9643900276, 2.7376630929),
    (6, 0): (0.7206273626, 4.9153023711),
    (7, 0): (0.8568079329, 3.3396631309),
    (8, -0.25): (0.5690733148, 6.0187078909),
    (8, 0): (0.5935552544, 5.5957926919),
    (9, 0): (0.7701977163, 3.8472012301),
    (10, 0): (0.5248079504, 6.1094402173),
    (11, 0): (0.7044678888, 4.2806688505),
    (12, 0): (0.4841964699, 6.4955984544),
}


if __name__ == "__main__":
    for key, (gap, weight) in EXPECT.items():
        e, w = run(*key)
        assert abs(e-gap) < 2e-8, "finite charged gap"
        assert abs(w-weight) < 2e-8, "finite pole weight"
