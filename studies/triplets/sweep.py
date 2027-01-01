# /// script
# requires-python = ">=3.12"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Regenerate off-site Fourier moments from a pinned public trial triple.

Supply tensors30.json from skudo492/spin-one-haldane-gap at
287420798d863638ce243ad21aa7180af0aa4bbe, certificate/tensors30.json.
This is a separate calculation for new lengths. No executable input.
"""

import hashlib
import json
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path

from flint import arb, arb_mat, ctx, fmpz_mat
import trial

PATH = Path(__file__).resolve().parent
SOURCE = "6655e7d47c1e63244bb9d2d5111560d55d4b420d777d4ce97a68e141717d0b83"
LENGTHS = [
    112,
    164,
    188,
    208,
    224,
    232,
    252,
    272,
    296,
    316,
    340,
    364,
    392,
    412,
    432,
    452,
    476,
    500,
    524,
    548,
    572,
    596,
    620,
    644,
    668,
    692,
    716,
    728,
    752,
    776,
    800,
    824,
    848,
    872,
    896,
    920,
    944,
    968,
    992,
    1016,
    1040,
    1064,
    1088,
    1112,
    1136,
]
SCALE = 10**23


def load(source):
    b = Path(source).read_bytes()
    assert hashlib.sha256(b).hexdigest() == SOURCE
    v = json.loads(b)
    d = v["q"]
    assert len(d) == 30 and all(x % 2 == 1 and abs(x) <= 5 for x in d)
    family = []
    for f, name in enumerate(("A", "B")):
        T = [fmpz_mat(30, 30) for i in range(3)]
        for s, i, j, x in v[name]:
            assert 0 <= s < 3 and 0 <= i < 30 and 0 <= j < 30
            assert d[j] - d[i] == 2 * (s - 1 - f)
            assert not T[s][i, j]
            T[s][i, j] = x
        family.append(T)
    return d, family


def one(task):
    source, c, lengths, label = task
    ctx.prec = 192
    started = time.monotonic()
    d, AB = load(source)
    spaces = {
        k: [(i, j) for i, j in product(range(30), repeat=2) if d[i] - d[j] == k]
        for k in range(-10, 11, 2)
    }
    M = (0, 0)
    X = (0, 1)
    Y = (1, 0)
    Z = (1, 1)

    def block(u, U, V=None):
        a, b = (AB[i] for i in U)
        e = u + 2 * (U[1] - U[0])
        if V is None:
            terms = list(zip(a, b))
            scale = 2**56
        else:
            k, l = (AB[i] for i in V)
            e += 2 * (V[1] - V[0])
            terms = [(a[i] * k[j] * t, b[r] * l[s]) for i, j, r, s, t in trial.bonds()]
            scale = 2**112
        p = [(x.tolist(), y.tolist()) for x, y in terms]
        return arb_mat(
            [
                [sum(x[i][r] * y[j][s] for x, y in p) for r, s in spaces[e]]
                for i, j in spaces[u]
            ]
        ) / arb(scale)

    def arcs(u, n):
        # Store E^j and a sum with one bond inside an open run of j sites.
        t, h = block(u, M), block(u, M, M)
        k = len(spaces[u])
        P = [arb_mat([[int(i == j) for i in range(k)] for j in range(k)]), t]
        Q = [arb_mat(k, k), arb_mat(k, k)]
        tail = None
        for j in range(2, n + 1):
            if j <= 16:
                P.append(t * P[-1])
                Q.append(t * Q[-1] + h * P[j - 2])
            else:
                if tail is None:
                    tail = P[15] * h
                P.append(P[16] * P[j - 16])
                Q.append(P[16] * Q[j - 16] + Q[16] * P[j - 16] + tail * P[j - 17])
        return P, Q

    def pair(a, b):
        return trial.pair(a, b)

    def box(x):
        z = x * SCALE
        a = z.lower().floor().unique_fmpz()
        b = z.upper().ceil().unique_fmpz()
        assert a is not None and b is not None and b - a <= 2, z
        return int(a)

    top = max(lengths)
    print("start", c, label, top, flush=True)
    T, F = arcs(c, top - 1)
    A = block(c, Z)
    E = block(c, M, Z) + block(c, Z, M)
    out = {
        n: [[box(pair(A, T[n - 1])), box(pair(A, F[n - 1]) + pair(E, T[n - 2]))]]
        for n in lengths
    }
    if c < 10:
        R, W = arcs(c + 2, top // 2 - 1)
        U, V = block(c, X), block(c + 2, Y)
        a, b = block(c, X, M), block(c + 2, M, Y)
        x, y = block(c, M, X), block(c + 2, Y, M)
        direct = block(c, X, Y)
        for i in range(top // 2):
            if i % 80 == 0:
                print(
                    "distance",
                    c,
                    label,
                    i,
                    "after",
                    round(time.monotonic() - started),
                    flush=True,
                )
            g = U * R[i] * V
            h = direct if i == 0 else U * W[i] * V + a * R[i - 1] * V + U * R[i - 1] * b
            w = x * R[i] * V + U * R[i] * y
            for n in lengths:
                if 2 * (i + 1) > n:
                    continue
                j = n - 2 - i
                assert j >= 1
                out[n].append(
                    [
                        box(pair(g, T[j])),
                        box(pair(g, F[j]) + pair(h, T[j]) + pair(w, T[j - 1])),
                    ]
                )
    target = Path("c30_" + str(c) + "_" + str(label) + ".json")
    target.write_text(json.dumps(out))
    print("finished", c, label, "after", round(time.monotonic() - started), flush=True)


def tasks(source):
    for c in (0, -2, 2, -4, 4, -6, 6, -8, 8, -10, 10):
        count = 3 if c in (0, -2) else 1
        for k in range(count):
            yield source, c, LENGTHS[k::count], k


def merge():
    out = {}
    for n in LENGTHS:
        z = out[str(n)] = {"G": [0] * (n // 2 + 1), "H": [0] * (n // 2 + 1)}
    for _, c, lens, label in tasks(None):
        a = json.loads(Path("c30_" + str(c) + "_" + str(label) + ".json").read_text())
        assert set(a) == set(map(str, lens))
        for n, w in a.items():
            assert len(w) == (1 if c == 10 else int(n) // 2 + 1)
            for i, (g, h) in enumerate(w):
                out[n]["G"][i] += g
                out[n]["H"][i] += h
    return out


if __name__ == "__main__":
    if sys.argv[1] == "join":
        z = merge()
        assert z == json.loads((PATH / "sweep.json").read_text())
        print("Checked", len(z), "periodic Fourier rows.")
    else:
        with ProcessPoolExecutor(max_workers=int(sys.argv[2])) as pool:
            list(pool.map(one, tasks(sys.argv[1])))
