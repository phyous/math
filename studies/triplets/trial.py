# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Rebuild the integer excitation and ground-state contractions with FLINT.

Default exact arithmetic. Use --ball for a fast independent enclosure test,
or --save to write the exact integer contractions for inspection.
The base triple is adapted from OpenAI's Apache-2.0 trial recipe. The
bond insertion, mixed traces and checks are additions. See NOTICE.
"""

from itertools import product
import argparse
import json
from pathlib import Path
from flint import fmpz_mat, arb_mat, ctx

ROOT = Path(__file__).resolve().parent
LENGTHS = (38, 140)
SHIFT = (700741, 500000)


def base():
    spins = [1, 1, 1, 1, 3, 3, 3, 5]
    diag = [-289, -84, -9, 33, -22, 27, 71, -11]
    off = iter([-11, -35, -28, -23, 16, -49, -6, -25, -20, -34, 9, -32, 1, 2, -16])
    p = [[0] * 8 for _ in range(8)]
    for a, x in enumerate(spins):
        p[a][a] = diag[a]
        for b, y in enumerate(spins):
            if y == x + 2:
                p[a][b] = next(off)
                p[b][a] = -p[a][b]
    labels = [(j, x, t) for j, x in enumerate(spins) for t in range(-x, x + 1, 2)]
    A = [fmpz_mat(26, 26) for _ in range(3)]
    for i, (a, x, t) in enumerate(labels):
        for j, (b, y, u) in enumerate(labels):
            if abs(u - t) > 2 or not p[a][b]:
                continue
            h = (t + x) // 2
            k = 1 + (u - t) // 2

            if x < y:
                r = (
                    2 * (x + 1 - h) * (x + 2 - h),
                    2 * (h + 1) * (x + 1 - h),
                    (h + 1) * (h + 2),
                )
            elif x > y:
                r = (2, -2, 1)
            else:
                r = (2 * (x + 1 - h), t, -h - 1)
            A[k][i, j] = p[a][b] * r[k]
    return [z[2] for z in labels], A


def bonds():
    for i, j in product(range(3), repeat=2):
        if (i - 1) * (j - 1):
            yield i, j, i, j, (i - 1) * (j - 1)
        for a in [-1, 1]:
            if 0 <= i + a <= 2 and 0 <= j - a <= 2:
                yield i, j, i + a, j - a, 1


def ingredients():
    d, A = base()
    I = fmpz_mat([[int(i == j) for i in range(26)] for j in range(26)])
    X = fmpz_mat(json.loads((ROOT / "defect.json").read_text()))
    assert X.nrows() == X.ncols() == 26
    assert all(
        not X[i, j] or d[i] + 2 == d[j] for i, j in product(range(26), repeat=2)
    ), "virtual charge shift"
    spaces = {
        c: [(i, j) for i, j in product(range(26), repeat=2) if d[i] - d[j] == c]
        for c in range(-10, 11, 2)
    }

    def arrays(raw):
        terms = []
        for a, b in raw:
            assert a.nrows() == b.nrows() == 26
            assert a.ncols() == b.ncols() == 26
            terms.append(
                (
                    [[int(x) for x in r] for r in a.tolist()],
                    [[int(x) for x in r] for r in b.tolist()],
                )
            )
        return terms

    def seam(M, N):
        return arrays(
            (s * (A[i] * M * A[j]), A[u] * N * A[v]) for i, j, u, v, s in bonds()
        )

    terms = {
        "T": arrays((a, a) for a in A),
        "O": seam(I, I),
        "C": seam(X, X),
        "U": seam(X, I),
        "V": seam(I, X),
        "M": arrays([(X, X)]),
        "A": arrays([(X, I)]),
        "B": arrays([(I, X)]),
    }
    return spaces, terms


def trace(X):
    return sum(X[i, i] for i in range(X.nrows()))


def pair(X, Y):
    assert X.nrows() == Y.ncols() and X.ncols() == Y.nrows()
    return sum(a * b for a, b in zip(X.entries(), Y.transpose().entries()))


def contractions(mat):
    spaces, terms = ingredients()
    top = max(LENGTHS)

    def block(key, c, e):
        ops = terms[key]
        return mat(
            [
                [sum(a[i][k] * b[j][l] for a, b in ops) for k, l in spaces[e]]
                for i, j in spaces[c]
            ]
        )

    def words(c):
        # T^j and the sum with one internal bond insertion.
        t = block("T", c, c)
        o = block("O", c, c)
        n = len(spaces[c])
        identity = mat([[int(i == j) for i in range(n)] for j in range(n)])
        w = [identity, t]
        f = [mat(n, n), mat(n, n)]
        for j in range(2, top + 1):
            w.append(t * w[j - 1])
            f.append(t * f[j - 1] + o * w[j - 2])
        return w, f, o

    out = {
        n: {"norm": 0, "bond": 0, "G": [0] * (n // 2 + 1), "H": [0] * (n // 2 + 1)}
        for n in LENGTHS
    }
    last = None
    for c in spaces:
        print("charge difference", c, flush=True)
        if last is None:
            t, f, o = words(c)
        else:
            t, f, o = last

        M = block("M", c, c)
        C = block("C", c, c)
        for n, z in out.items():
            z["norm"] += trace(t[n])
            z["bond"] += pair(o, t[n - 2])
            z["G"][0] += pair(M, t[n])
            z["H"][0] += pair(M, f[n]) + pair(C, t[n - 2])
        if c + 2 not in spaces:
            break
        nxt = c + 2
        last = words(nxt)
        r, g, _ = last
        A = block("A", c, nxt)
        B = block("B", nxt, c)
        U = block("U", c, nxt)
        V = block("V", nxt, c)
        for k in range(1, top // 2 + 1):
            # Contractions with the high-length block on the right.
            split = A * r[k]
            sep = split * B
            inner = A * g[k] * B
            crossed = U * r[k - 1] * B + A * r[k - 1] * V
            for n, z in out.items():
                if 2 * k > n:
                    continue
                z["G"][k] += pair(sep, t[n - k])
                z["H"][k] += (
                    pair(sep, f[n - k])
                    + pair(inner, t[n - k])
                    + pair(crossed, t[n - k - 1])
                )
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--ball",
        action="store_true",
        help="validate intervals around all exact contractions",
    )
    ap.add_argument(
        "--save",
        action="store_true",
        help="write exact contractions to rebuilt.json in working directory",
    )
    args = ap.parse_args()
    assert not (args.ball and args.save)
    ctx.prec = 224
    result = contractions(arb_mat if args.ball else fmpz_mat)
    if args.save:
        with open("rebuilt.json", "x") as stream:
            json.dump(result, stream, default=int, indent=1)
            stream.write("\n")
    for n, z in result.items():
        assert z["norm"] > 0
        cmp = SHIFT[1] * z["bond"] + SHIFT[0] * z["norm"]
        print(n, "negative shifted trial", cmp < 0, flush=True)
        if n == 140:
            assert cmp < 0, "ground-state trial sign"
    if not args.save:
        expected = json.loads((ROOT / "contractions.json").read_text())
        for n, z in result.items():
            assert set(z) == set(expected[str(n)])
            for key, val in z.items():
                xs = val if isinstance(val, list) else [val]
                ys = expected[str(n)][key]
                ys = ys if isinstance(ys, list) else [ys]
                assert len(xs) == len(ys)
                for x, y in zip(xs, ys):
                    if args.ball:
                        assert x.contains(y) and x.rad() * 10**16 < abs(x), (
                            "ball contraction missed"
                        )
                    else:
                        assert x == y, "integer contraction missed"
        print("Exact match" if not args.ball else "Enclosures match")


if __name__ == "__main__":
    main()
