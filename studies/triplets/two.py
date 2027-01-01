# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Two bond excitations on one 112-site ring. Real or complex ball contractions."""

import argparse
import json
import time
from functools import lru_cache
from pathlib import Path

from flint import acb, acb_mat, arb, ctx, fmpq

import trial


def run(n, j, r, t, verbose=False):
    assert n % 2 == 0 and n >= 4 and 0 <= j < n // 2
    assert 0 < r < n and 0 < t < n and (j + r) % 2 == (j + t) % 2 == 1
    charges, operators = trial.ingredients()

    @lru_cache(None)
    def block(key, u, v):
        elements = operators[key]
        scale = 2 ** (
            18 * int(key == "T")
            + 36 * int(key in "OUVC")
            + 12 * (int(key in "ABUV") + 2 * int(key in "MC"))
        )
        return (
            acb_mat(
                [
                    [sum(a[i][k] * b[l][m] for a, b in elements) for k, m in charges[v]]
                    for i, l in charges[u]
                ]
            )
            / scale
        )

    def count(x):
        return (0, 1, 1, 2)[x]

    def angle(i, h):
        a = arb(fmpq(i * h, n))
        return a.sin_pi(), a.cos_pi()

    def identity(u):
        m = len(charges[u])
        return acb_mat([[int(i == k) for k in range(m)] for i in range(m)])

    g, h = acb(0), acb(0)
    start = time.monotonic()
    for u in charges:
        if verbose:
            print(
                "Sector",
                u,
                j,
                r,
                t,
                "at",
                round(time.monotonic() - start, 1),
                flush=True,
            )

        def end(x, y, u=u):
            return u + 2 * (count(x) - count(y))

        d = {(0, 0): identity(u)}
        for k in range(1, n):
            sn, cs = angle(k, j)
            phase = acb(cs, sn) * (-1) ** k
            for z in range(2):
                sn, cs = angle(k, (r, t)[z])
                q = phase if z == 0 else phase.conjugate()
                out = d.copy()

                def add(key, matrix, out=out):
                    out[key] = out[key] + matrix if key in out else matrix

                for (x, y), value in d.items():
                    state = (x, y)[z]
                    if state == 3:
                        continue
                    v = end(x, y)
                    w = v + (2 if z == 0 else -2)
                    if w not in charges:
                        continue
                    entry = (value * block("AB"[z], v, w)) * q

                    def key(i, x=x, y=y, z=z):
                        return (i, y) if z == 0 else (x, i)

                    if state == 0:
                        add(key(1), entry * cs)
                        add(key(2), entry * sn)
                    else:
                        add(key(3), entry * (sn if state == 1 else -cs))
                d = out
            if k < n - 1:
                d = {
                    xy: value * block("T", end(*xy), end(*xy))
                    for xy, value in d.items()
                }
        for (x, y), value in d.items():
            if x not in (2, 3) or y not in (2, 3):
                continue
            v = end(x, y)
            i = (x == 2) + 2 * (y == 2)
            mid = identity(u) if not i else block("IABM"[i], v, u)
            g += trial.pair(value, block("T", v, v) * mid * block("T", u, u))
            h += trial.pair(value, block("OUVC"[i], v, u))
    if r == t or j == 0:
        assert g.imag.contains(0) and h.imag.contains(0), "reality"
    if r == t:
        assert g.real > 0

    def record(b):
        if b.contains(0):
            assert b.abs_upper() * 10**20 < 1
            return 0
        w = (b * 10**20).floor().unique_fmpz()
        assert w is not None, "precision too low"
        return int(w)

    return [record(g.real), record(h.real), record(g.imag), record(h.imag)]


def one(n, j, r, t):
    ctx.prec = 320
    ctx.threads = 1
    name = f"m_{n}_{j}_{r}_{t}.json"
    value = run(n, j, r, t, True)
    print(name, value, flush=True)
    Path(name).write_text(json.dumps(value) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("parameters", nargs=4, type=int)
    one(*parser.parse_args().parameters)
