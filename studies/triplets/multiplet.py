"""Integer min-max bounds for two-insertion subspaces. Units are 10^-6."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def positive(a):
    """Leading minors by fraction-free elimination."""
    last = 1
    for k, row in enumerate(a):
        pivot = row[k]
        if pivot <= 0:
            return False
        for j in range(k + 1, len(a)):
            for i in range(k + 1, len(a)):
                p, r = divmod(a[j][i] * pivot - a[j][k] * row[i], last)
                assert r == 0
                a[j][i] = p
        last = pivot
    return True


def read(data, s, j, r, t):
    if s == 2:
        row = data[f"m_112_{j}_{r}_{t}"]
        if len(row) == 2:
            assert j == 0 or r == t
            row = row + [0, 0]
        if j == 0 or r == t:
            assert row[2:] == [0, 0]
        return row
    v = [0] * 4
    for k in range(3 - s):
        a = data[f"p_112_{j}_{r}_{t}_{s}_{k}"]
        assert len(a) == 4 and all(type(i) == int for i in a)
        for i in range(4):
            v[i] += (-1 if k == 1 else 1) * a[i]
    if r == t or j == 0:
        assert all(abs(i) <= 3 - s for i in v[2:]), "Hermitian"
        v[2:] = [0, 0]
    return v


def matrices(data, s, j):
    n = 112
    modes = [1 + (j + s) % 2 + 2 * x for x in range(3 if s == 2 and j <= 3 else 2)]
    a = {}
    for z, r in enumerate(modes):
        for w, t in enumerate(modes[z:], z):
            row = read(data, s, j, r, t)
            assert len(row) == 4 and all(type(x) == int for x in row)
            g, h, u, v = row
            a[z, w] = g, h, u, v
            a[w, z] = g, h, -u, -v

    def exceeds(k, f, b):
        # prove f*G - b*Hbond > 0 by a row-sum error allowance
        m = 2 * k
        d = [[0] * m for r in range(m)]
        for x in range(k):
            for y in range(k):
                g, h, u, v = a[x, y]
                d[x][y] = d[x + k][y + k] = f * g - b * h
                d[x + k][y] = f * u - b * v
                d[x][y + k] = -d[x + k][y]
        for r in range(m):
            d[r][r] -= m * (3 - s) * (abs(f) + abs(b))
        return positive(d)

    assert exceeds(len(modes), 1, 0), "independence"
    out = []
    for k in range(1, len(modes) + 1):
        low, high = 0, 2000000

        def valid(p):
            return exceeds(k, p - n * 1401482, n * 10**6)

        assert valid(high)
        while high - low > 1:
            t = (low + high) // 2
            if valid(t):
                high = t
            else:
                low = t
        assert valid(high)
        out.append(high)
    return out


def levels(quiet=True):
    data = json.loads((ROOT / "pairdata.json").read_text())
    assert len(data) == 129, "pair record count"
    result = []
    for s in (2, 1, 0):
        for j in range(7):
            if s == j == 0:
                continue
            v = matrices(data, s, j)
            if not quiet:
                print("spin", s, "momentum", j, v)
            for E in v:
                result.append((E, (2 * s + 1) * (1 if j == 0 else 2)))
    return result


if __name__ == "__main__":
    print(len(levels(False)), "subspace bounds")
