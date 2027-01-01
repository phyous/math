"""Ordered spin components of a pair of virtual insertions on a spin-one ring.
Run with Python 3.12 and python-flint 0.9.0. Do not use -O.
"""

import json, sys, time
from functools import lru_cache
from pathlib import Path
from itertools import product
from concurrent.futures import ProcessPoolExecutor

from flint import fmpz_mat, acb_mat, acb, arb, fmpq, ctx
import trial


def operators():
    d, A = trial.base()
    I = fmpz_mat([[int(i == k) for i in range(26)] for k in range(26)])
    raw = json.loads((Path(__file__).resolve().parent / "defect.json").read_text())
    L = fmpz_mat(26, 26)
    R = fmpz_mat(26, 26)
    X = fmpz_mat(26, 26)
    dims = [1, 1, 1, 1, 3, 3, 3, 5]
    i = 0
    for x in dims:
        for h in range(x + 1):
            if h > 0:
                L[i + h, i + h - 1] = x + 1 - h
            if h < x:
                R[i + h, i + h + 1] = h + 1
        j = 0
        for y in dims:
            if abs(x - y) <= 2:
                terms = []
                for h in range(x + 1):
                    k = h + 1 + (y - x) // 2
                    if 0 <= k <= y:
                        r = 1 if y < x else h + 1 if y == x else (h + 1) * (h + 2) // 2
                        terms.append((i + h, j + k, r))
                w = sum(t * t for _, _, t in terms)
                p = sum(raw[a][b] * t for a, b, t in terms)
                v = (512 * p + w) // (2 * w)
                for a, b, t in terms:
                    X[a, b] = t * v
            j += 1 + y
        i += 1 + x
    nil = fmpz_mat(26, 26)
    for i, m in enumerate(A):
        assert L * m - m * L == (-A[i - 1] if i else nil)
        assert R * m - m * R == (-2 * A[i + 1] if i < 2 else nil)
    B = L * X - X * L
    C = L * B - B * L
    assert (
        R * X - X * R == nil
        and R * B - B * R == 2 * X
        and R * C - C * R == 2 * B
        and L * C == C * L
    )
    O = [X, B, C]
    for k, m in enumerate(O):
        assert all(
            d[b] - d[a] == 2 * (1 - k) or not m[a, b]
            for a, b in product(range(26), repeat=2)
        )
    return d, A, I, O


def ordered(n, j, r, t, s, k, verbose=False):
    # Spin s. Sum over k=0,...,2-s using the signed Clebsch coefficients.
    assert n % 2 == 0 and 0 <= j < n // 2 and s in [0, 1, 2] and 0 <= k <= 2 - s
    assert 0 < r < n and 0 < t < n and (j + r + s) % 2 == (j + t + s) % 2 == 1
    d, A, I, O = operators()
    charges = {
        u: [(x, y) for x, y in product(range(26), repeat=2) if d[x] - d[y] == u]
        for u in range(-10, 11, 2)
    }
    i1, i2 = O[k], O[2 - s - k]
    j1, j2 = O[0], O[2 - s]
    keys = {
        "T": [(x, x) for x in A],
        "P": [(i1, I)],
        "Q": [(i2, I)],
        "R": [(I, j1)],
        "S": [(I, j2)],
    }
    exps = dict(T=18, P=20, Q=20, R=20, S=20)
    for c in range(4):
        M = i2 if c & 1 else I
        N = j2 if c & 2 else I
        keys["G" + str(c)] = [(M, N)]
        keys["H" + str(c)] = [
            (s0 * (A[i] * M * A[p]), A[u] * N * A[v])
            for i, p, u, v, s0 in trial.bonds()
        ]
        exps["G" + str(c)] = 20 * c.bit_count()
        exps["H" + str(c)] = 20 * c.bit_count() + 36

    @lru_cache(None)
    def block(code, u, v):
        terms = keys[code]
        return acb_mat(
            [
                [sum(a[i, x] * b[h, y] for a, b in terms) for x, y in charges[v]]
                for i, h in charges[u]
            ]
        ) / (2 ** exps[code])

    def angle(i, h):
        z = arb(fmpq(i * h, n))
        return z.sin_pi(), z.cos_pi()

    g, h = acb(0), acb(0)
    start = time.monotonic()
    for u, sec in charges.items():
        if verbose and u % 4 == 2:
            print(
                "component",
                j,
                r,
                t,
                s,
                k,
                "sector",
                u,
                "after",
                round(time.monotonic() - start),
                flush=True,
            )

        def end(x, y):
            return u + 2 * ((0, 1 - k, 1 - k, s)[x] - (0, 1, 1, s)[y])

        table = {(0, 0): acb_mat([[int(a == b) for a in sec] for b in sec])}
        for m in range(1, n):
            sn, cs = angle(m, j)
            phase = acb(cs, sn) * (-1) ** m
            for z in range(2):
                sn, cs = angle(m, (r, t)[z])
                p = phase if not z else phase.conjugate()
                out = table.copy()

                def add(q, C):
                    out[q] = out[q] + C if q in out else C

                for (x, y), V in table.items():
                    state = (x, y)[z]
                    if state == 3:
                        continue

                    def pair(a):
                        return (x, a) if z else (a, y)

                    v = end(x, y)
                    w = end(*pair(1 if state == 0 else 3))
                    if w not in charges:
                        continue
                    code = "PQRS"[2 * z + int(state != 0)]
                    P = (V * block(code, v, w)) * p
                    if state == 0:
                        add(pair(1), P * cs)
                        add(pair(2), P * sn)
                    else:
                        add(pair(3), P * (sn if state == 1 else -cs))
                table = out
            if m < n - 1:
                table = {a: b * block("T", end(*a), end(*a)) for a, b in table.items()}
        for (x, y), V in table.items():
            if x not in [2, 3] or y not in [2, 3]:
                continue
            v = end(x, y)
            l = int(x == 2) + 2 * int(y == 2)
            sign = (-1) ** (s * l.bit_count())
            G = block("T", v, v) * block("G" + str(l), v, u) * block("T", u, u)
            g += sign * trial.pair(V, G)
            h += sign * trial.pair(V, block("H" + str(l), v, u))
    return g, h


def record(a):
    if a.contains(0):
        assert a.abs_upper() * 10**20 < 1
        return 0
    t = (a * 10**20).floor().unique_fmpz()
    assert t is not None
    return int(t)


def one(n, j, r, t, s, k):
    ctx.prec = 320
    ctx.threads = 1
    g, h = ordered(n, j, r, t, s, k, True)
    path = f"p_{n}_{j}_{r}_{t}_{s}_{k}.json"
    val = [record(x) for x in [g.real, h.real, g.imag, h.imag]]
    print(path, val, flush=True)
    Path(path).write_text(json.dumps(val) + "\n")


def jobs():
    for s in (1, 0):
        for j in range(7):
            if s == 0 and j == 0:
                continue
            m = 1 + (s + j) % 2
            for r in [m, m + 2]:
                for t in [m, m + 2]:
                    if t < r:
                        continue
                    for k in range(3 - s):
                        yield (112, j, r, t, s, k)


if __name__ == "__main__":
    if sys.argv[1] == "pool":
        with ProcessPoolExecutor(max_workers=int(sys.argv[2])) as pool:
            for f in [pool.submit(one, *a) for a in jobs()]:
                f.result()
    else:
        one(*map(int, sys.argv[1:]))
