# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Replay the thermal-floor trials used for the bound 0.266.

Run alongside trial.py and defect.json from the main certificate.
"""

from itertools import product
import json
from pathlib import Path
from flint import fmpz_mat
from trial import base, bonds, trace, pair

ROOT = Path(__file__).resolve().parent


def ingredients(neutral=False):
    d, A = base()
    I = fmpz_mat([[int(i == j) for i in range(26)] for j in range(26)])
    X = fmpz_mat(json.loads((ROOT / "defect.json").read_text()))
    assert X.nrows() == X.ncols() == 26
    assert all(
        not X[i, j] or d[i] + 2 == d[j] for i, j in product(range(26), repeat=2)
    ), "virtual charge shift"
    if neutral:
        W = fmpz_mat(26, 26)
        for j in range(1, 26):
            if d[j - 1] + 2 == d[j]:
                # Within a virtual spin block
                l = 1 if j < 8 else 3 if j < 20 else 5
                W[j, j - 1] = (l + d[j]) // 2 - 1 - l
        X = W * X - X * W
        assert all(not X[i, j] or d[i] == d[j] for i, j in product(range(26), repeat=2))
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


def contractions(mat, twisted=False, neutral=False, lengths=None):
    spaces, terms = ingredients(neutral)
    if lengths is None:
        lengths = (34,) if twisted else (34, 132)
    top = max(lengths)
    step = 0 if neutral else 2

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
        for n in lengths
    }
    last = None
    for c in spaces:
        print("charge difference", c, flush=True)
        if last is None:
            t, f, o = words(c)
        else:
            t, f, o = last

        sign = -1 if twisted and c % 4 == 2 else 1
        M = block("M", c, c)
        C = block("C", c, c)
        for n, z in out.items():
            z["norm"] += sign * trace(t[n])
            z["bond"] += sign * pair(o, t[n - 2])
            z["G"][0] += sign * pair(M, t[n])
            z["H"][0] += sign * pair(M, f[n]) + sign * pair(C, t[n - 2])
        if c + step not in spaces:
            break
        nxt = c + step
        last = words(nxt) if step else None
        r, g = last[:2] if step else (t, f)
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
                z["G"][k] += sign * pair(sep, t[n - k])
                z["H"][k] += sign * (
                    pair(sep, f[n - k])
                    + pair(inner, t[n - k])
                    + pair(crossed, t[n - k - 1])
                )
    return out


def all_results():
    out = contractions(fmpz_mat, True, False)
    out["neutral"] = contractions(fmpz_mat, True, True)[34]
    out["charged"] = out.pop(34)
    out.update(contractions(fmpz_mat))
    return json.loads(json.dumps(out, default=int))


if __name__ == "__main__":
    result = all_results()
    target = ROOT / "sharp_data.json"
    assert result == json.loads(target.read_text()), "integer contraction missed"
    print("All four ordinary and twisted contraction tables reproduced")
