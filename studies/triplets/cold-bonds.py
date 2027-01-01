"""Independent floating point challenge. Use OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 python3 cold-bonds.py tensors30.json sweep.json.
Staggering perfect matchings on the physical ring reduces the energy insertion
to a derivative of a matrix-power trace. No recurrence on one-site arcs.
"""

import numpy as np, sys, json, hashlib
from functools import lru_cache
from pathlib import Path

raw = Path(sys.argv[1]).read_bytes()
assert (
    hashlib.sha256(raw).hexdigest()
    == "6655e7d47c1e63244bb9d2d5111560d55d4b420d777d4ce97a68e141717d0b83"
)
source = json.loads(raw)
tbl = json.loads(Path(sys.argv[2]).read_text())
N = 30
assert len(tbl) == 45
t = np.zeros((2, 3, N, N))
for lab, key in enumerate(["A", "B"]):
    for u, i, j, x in source[key]:
        t[lab, u, i, j] = x * 2.0**-28
sp = np.diag([-1.0, 0, 1])
up = np.diag([1.0, 1], -1)
bond = np.kron(sp, sp) + np.kron(up, up.T) + np.kron(up.T, up)
charge = np.subtract.outer(source["q"], source["q"]).ravel()
groups = [np.flatnonzero(charge == c) for c in sorted(set(charge))]


@lru_cache(None)
def gate(a, b, c, d):
    # a,b on the bra and c,d on the ket are tensor-type codes.
    L = (t[a, :, None] @ t[b, None, :]).reshape(9, N, N)
    R = (t[c, :, None] @ t[d, None, :]).reshape(9, N, N)

    def make(K):
        return np.einsum("aij,akl->ikjl", L, K).reshape(N * N, N * N)

    return make(R), make((bond @ R.reshape(9, N * N)).reshape(9, N, N))


def dualmul(A, B):
    x, d = A
    y, e = B
    return x @ y, d @ y + x @ e


def trace(A):
    return tuple(np.trace(x) for x in A)


def extract(A, first, last):
    return tuple(x[np.ix_(groups[first], groups[last])] for x in A)


def scalar(n, s, parity, i):
    # Pair-j contains physical sites 2j−parity and 2j−parity+1.
    # Rotate pairs so site 0 (one bra defect) belongs to pair zero.
    first = parity
    second = (s + parity) % n
    p, o = divmod(second, 2)
    X = [int(first == 0), int(first == 1)]
    Y = [int(o == 0), int(o == 1)]
    if p == 0:
        A = extract(gate(*X, *Y), i, i)
        return trace(dualmul(A, powgate(i, n // 2 - 1)))
    # Determine the intermediate block by nonzero entries, without a
    # prescribed sign convention for the virtual displacement.
    A = gate(*X, 0, 0)
    B = gate(0, 0, *Y)
    ans = np.zeros(2)
    for j in channels(first, i):
        v = dualmul(extract(A, i, j), powgate(j, p - 1))
        w = dualmul(extract(B, j, i), powgate(i, n // 2 - p - 1))
        ans += trace(dualmul(v, w))
    return ans


@lru_cache(None)
def channels(first, i):
    g = gate(int(first == 0), int(first == 1), 0, 0)
    return [j for j in range(len(groups)) if any(np.any(x) for x in extract(g, i, j))]


@lru_cache(360)
def powgate(i, r):
    if r == 0:
        x = np.eye(len(groups[i]))
        return x, 0 * x
    x = extract(gate(0, 0, 0, 0), i, i)
    if r == 1:
        return x
    a = powgate(i, r // 2)
    u = dualmul(a, a)
    return dualmul(u, x) if r % 2 else u


maxerr = 0.0
cnt = 0
for n in sorted(map(int, tbl)):
    check = np.empty((n // 2 + 1, 2))
    row = tbl[str(n)]
    for s in range(n // 2 + 1):
        v = np.array(
            [
                sum(
                    (np.asarray(scalar(n, s, p, i)) for i in range(len(groups))),
                    np.zeros(2),
                )
                for p in (0, 1)
            ]
        )
        truth = np.array([row["G"][s], row["H"][s]], dtype=float) / 1e23
        scale = np.array([1, 1, n])
        err = np.max(np.abs(np.r_[v[:, 0] - truth[0], sum(v[:, 1]) - truth[1]]) / scale)
        maxerr = max(maxerr, err)
        assert err < 5e-12, (n, s, v, truth, err)
        check[s] = [np.mean(v[:, 0]), sum(v[:, 1])]
        cnt += 1
    cints = np.array([row["G"], row["H"]], dtype=float).T / 1e23

    def waves(data):
        return np.fft.rfft(np.vstack([data, data[-2:0:-1]]), axis=0).real

    ff, gg = waves(check), waves(cints)
    assert np.min(ff[-22:, 0]) > 0
    fe = ff[-22:, 1] / ff[-22:, 0]
    ge = gg[-22:, 1] / gg[-22:, 0]
    discrepancy = np.max(np.abs(fe - ge))
    assert discrepancy < 1e-8, (n, discrepancy)
    print("Fourier test", n, discrepancy)
    print("passed", n, maxerr)
print(cnt, "staggered tests. Max norm or intensive energy error", maxerr)
