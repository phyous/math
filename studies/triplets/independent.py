# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0", "python-flint==0.9.0"]
# ///
"""Independent modular test of the excitation contractions.

Run next to trial.py and the two JSON files. The test uses the supplied virtual tensors. It fixes a
physical bond and sums BOTH insertion positions by differentiating
a product of site weights. Neither insertion is held fixed.
"""

import json
from pathlib import Path
import numpy as np

folder = Path(__file__).resolve().parent
from trial import base

charges, raw = base()
charges = np.array(charges)
A = np.array([x.tolist() for x in raw], dtype=np.int64)
X = np.array(json.loads((folder / "defect.json").read_text()), dtype=np.int64)
data = json.loads((folder / "contractions.json").read_text())


def check_tensors():
    ell = np.array([1] * 8 + [3] * 12 + [5] * 6)
    r = (ell + charges) // 2
    W = np.diag(np.where(r[1:], r[1:] - 1 - ell[1:], 0), -1)
    # A total physical raising operation on the ordinary MPS
    # telescopes to a virtual commutator.
    assert np.array_equal(W @ A - A @ W, np.array([A[0] * 0, A[0], A[1]]))
    for a, j in [*zip(A, [-2, 0, 2]), (X, 2)]:
        i, k = np.nonzero(a)
        assert np.all(charges[k] - charges[i] == j)
    assert max(abs(X).flat) < 10000 and max(abs(A).flat) < 10000


def reduce(a, p):
    return (a.astype(np.int64) % p).astype(float)


def first_pair(z, p):
    # Nilpotent labels 1 and 2 mark top and bottom layers.
    # The coefficient 3 carries one occurrence of each.
    # Inserting after site 0 or 1 gives AXB + phase ABX.
    def inv(v):
        return pow(v, -1, p)

    def layer(phase):
        raw = A[:, None] @ A[None, :]
        marked = (A[:, None] @ X @ A[None, :] + phase * (raw @ X)) % p
        return [raw % p, marked]

    bra = layer(inv(z))
    ket = layer(z)
    h = np.diag([-1, 0, 1])
    u = np.diag([1, 1], 1)
    H = np.kron(h, h) + np.kron(u, u.T) + np.kron(u.T, u)

    def contraction(a, b):
        l = bra[a & 1].reshape((9, -1))
        r = ket[(a >> 1) & 1].reshape((9, -1))
        M = l.T @ (H @ r if b else r)
        return M.reshape(26, 26, 26, 26).transpose(0, 2, 1, 3).reshape(676, 676) % p

    return [[contraction(c, b) for c in range(4)] for b in range(2)]


def test(n, p, g, exc):
    assert pow(g, n, p) == 1 and all(pow(g, a, p) != 1 for a in range(1, n))
    # All arguments to floating products are integral. This bound
    # includes phase factors applied after each block product.
    assert 4 * 676 * p**3 < 2**52
    blocks = [
        np.where((charges[:, None] - charges).ravel() == d)[0]
        for d in range(-10, 11, 2)
    ]
    layers = [A, (A @ X) % p]
    site = [
        sum(np.kron(a, b) for a, b in zip(layers[c & 1], layers[c >> 1])) % p
        for c in range(4)
    ]
    shift = [0, 1, -1, 0]
    marks = [(c, i, c ^ i) for c in range(4) for i in range(4) if c | i == c]

    def indices(u):
        return blocks[u] if 0 <= u < len(blocks) else np.array([], dtype=int)

    for k in range(exc + 1):
        z = pow(g, n // 2 + k, p)
        a = first_pair(z, p)
        total = np.zeros(2)
        for d, starts in enumerate(blocks):
            edges = [indices(d + x) for x in shift]
            old = [
                np.vstack([a[b][c][np.ix_(starts, edges[c])] for b in range(2)]).astype(
                    float
                )
                for c in range(4)
            ]
            action = [
                (c, i, r, site[r][np.ix_(edges[i], edges[c])].astype(float))
                for c, i, r in marks
            ]
            for s in range(2, n):
                phase = (1, pow(z, -s, p), pow(z, s, p), 1)
                new = [np.zeros_like(x) for x in old]
                for c, i, r, M in action:
                    new[c] += phase[r] * (old[i] @ M)
                old = [reduce(x, p) for x in new]
            for b, v in enumerate(np.vsplit(old[3], 2)):
                total[b] += np.trace(v)

        # Each separation is counted n times in the norm.
        # For H the physical bond was kept fixed instead.
        def evalpoly(name):
            u = data[str(n)][name]
            return sum(pow(z, i, p) * u[min(i, n - i)] for i in range(n)) % p

        assert int(total[0]) % p == n * evalpoly("G") % p, (
            "modular excitation norm mismatch"
        )
        assert int(total[1]) % p == evalpoly("H"), (
            "modular single-bond excitation mismatch"
        )
        print(n, p, k, *map(int, total % p), flush=True)


if __name__ == "__main__":
    check_tensors()
    test(38, 761, 5, 3)
    test(140, 701, 23, 10)
