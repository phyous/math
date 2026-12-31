from itertools import combinations, product
from pathlib import Path
import runpy
import math

explain = runpy.run_path(str(Path("check.py")))["explain"]


def audit(m, n, L):
    E = list(combinations(range(m), 2))

    def table(a):
        t = [[0] * m for x in range(m)]
        for (i, j), z in zip(E, a):
            t[i][j] = z
            t[j][i] = n - z
        return t

    allout = list(product(range(n + 1), repeat=len(E)))
    full = (1 << len(allout)) - 1
    win = 0
    for k, x in enumerate(allout):
        a = table(x)
        if sum(a[0]) == max(map(sum, a)):
            win |= 1 << k
    prices = [[((i + 17) * (j + 5) * (i + j + 3)) % 31 - 16 for j in range(m)] for i in range(m)]
    rows = []
    for h, (i, j) in enumerate(E):
        row = []
        for u in range(n + 1):
            for v in range(n - u + 1):
                if 0 < u + v <= L:
                    bit = sum(1 << k for k, x in enumerate(allout) if u <= x[h] <= n - v)
                    row.append((u + v, prices[i][j] * u + prices[j][i] * v, bit))
        rows.append(row)
    best = {}
    ntest = [0]

    def subsets(start, active, size, price):
        ntest[0] += 1
        if not active & win:
            while active:
                b = active & -active
                k = b.bit_length() - 1
                best[k] = min(best.get(k, (9999, 0)), (size, price))
                active ^= b
            return
        if size == L:
            return
        for j in range(start, len(rows)):
            for wt, pr, mask in rows[j]:
                if wt + size <= L:
                    subsets(j + 1, active & mask, size + wt, price + pr)

    subsets(0, full, 0, 0)
    assert win.bit_count() + len(best) == len(allout)
    for k, val in best.items():
        a = table(allout[k])
        size, price, S, _ = explain(a, 0, prices)
        assert (size, price) == val
        test = win
        for j, (u, v) in enumerate(E):
            z = S.get((u, v), 0)
            w = S.get((v, u), 0)
            if z + w:
                idx = sum(1 for a0 in range(z) for b0 in range(n - a0 + 1) if 0 < a0 + b0 <= L)
                idx += sum(1 for b0 in range(w) if 0 < z + b0 <= L)
                test &= rows[j][idx][-1]
        assert not test
    print(m, n, "completions", len(allout), "losses", len(best), "states", ntest[0])


audit(6, 1, 6)
audit(4, 3, 10)
audit(3, 10, 21)
