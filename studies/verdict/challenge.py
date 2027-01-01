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




def can_complete(m, n, X):
    """Can zero tie or win? Reassign free results via residual paths."""
    V = range(1, m)
    best = n * (m - 1) - sum(X.get((j, 0), 0) for j in V)
    # Give zero every free result against it. Start by giving each other
    # free result to the smaller of its endpoints.
    free = [[0] * m for _ in range(m)]
    for i, j in combinations(V, 2):
        free[i][j] = n - X.get((i, j), 0) - X.get((j, i), 0)
        assert free[i][j] >= 0
    def scores():
        return [sum(free[i]) + sum(X.get((i, j), 0) for j in range(m))
                for i in range(m)]
    s = scores()
    while (start := next((i for i in V if s[i] > best), None)) is not None:
        pred, queue = {start: None}, [start]
        for i in queue:
            if s[i] < best:
                break
            for j in V:
                if j not in pred and free[i][j]:
                    pred[j] = i
                    queue.append(j)
        else:
            # The reachable set has positive total surplus and no free
            # wins against its complement. No reassignment can fix it.
            return False
        end, path = i, []
        while i != start:
            path.append((pred[i], i))
            i = pred[i]
        d = min(s[start] - best, best - s[end], *(free[i][j] for i, j in path))
        for i, j in path:
            free[i][j] -= d
            free[j][i] += d
        s[start] -= d
        s[end] += d
    assert s == scores() and max(s[1:]) <= best
    return True


def all_budgets(a, p):
    """All cuts and *all* relevant unit counts, including price ties."""
    from itertools import accumulate
    m, n = len(a), a[0][1] + a[1][0]
    V = set(range(1, m))
    def choices(edges):
        costs = sorted(c for i, j in edges for c in [p[i][j]] * a[i][j])
        return list(accumulate(costs, initial=0))
    opt, singleton = None, None
    for k in range(1, m):
        required = k * (m - 1) * n + 1 - n * k * (k - 1) // 2
        for inside in combinations(V, k):
            outside = V.difference(inside)
            # A disclosed unit contributes k+1, k or 1. Zero contributions
            # cannot occur in a size optimum, even at negative prices.
            A = choices((i, 0) for i in inside)
            B = choices((i, 0) for i in outside)
            C = choices(product(inside, outside))
            for u, x in enumerate(A):
                for v, y in enumerate(B):
                    w = max(0, required - (k + 1) * u - k * v)
                    if w < len(C):
                        val = u + v + w, x + y + C[w]
                        if opt is None or val < opt:
                            opt = val
        if k == 1:
            singleton = opt
    return opt, singleton


def tilted(m, n, sweeps):
    a = [[(n // 2) * int(i != j) for j in range(m)] for i in range(m)]
    for i, j in sweeps:
        a[i][j], a[j][i] = n, 0
    return a


def large_regression():
    from random import Random
    cyclic = runpy.run_path(str(Path("check.py")))["cyclic"]
    rng = Random(870128)
    tilt = [(0, 1), (0, 2), (3, 0), (4, 0), (2, 3), (2, 4)]
    cases = [tilted(12, 4, [(2, 1)]), cyclic(5, 100)]
    cases += [tilted(m, 2, tilt) for m in (12, 14)]
    for m, n in ((11, 3), (12, 1), (12, 3), (12, 2)):
        a = [[0] * m for _ in range(m)]
        for i, j in combinations(range(m), 2):
            a[i][j] = rng.randrange(n + 1)
            a[j][i] = n - a[i][j]
        assert sum(a[0]) < max(map(sum, a))
        cases.append(a)
    cases += [tilted(m, 10**80, tilt) for m in (18, 24)]
    calls = 0
    for a in cases:
        m, n = len(a), a[0][1] + a[1][0]
        p = [[rng.randrange(-55, 55) for _ in a] for _ in a]
        L, price, X, K = explain(a, 0, p)
        assert L == sum(X.values())
        assert price == sum(c * p[i][j] for (i, j), c in X.items())
        if m <= 14:
            optimum, single = all_budgets(a, p)
            assert L == optimum[0], "all budgets disagree on minimum cardinality"
            assert price == optimum[1], "all budgets disagree on signed price"
            if (m, n) == (5, 100):
                assert optimum[0] == 301, "cyclic coalition benchmark changed"
                assert single[0] == 401, "single-rival benchmark changed"
            if (m, n) in ((12, 2), (14, 2)) and a == tilted(m, n, tilt):
                assert single[0] - optimum[0] == n, "even tournament saving changed"
        else:
            assert L == n * (m - 2) + 1 and len(K) == m - 2
        assert not can_complete(m, n, X), "completion oracle found a co-winner"
        for e in X:
            Y = X.copy()
            Y[e] -= 1
            assert can_complete(m, n, Y), "completion oracle found a redundant unit"
        calls += len(X) + 1
    print("Budget oracles", len(cases) - 2, "residual completion tests", calls)


large_regression()
audit(6, 1, 6)
audit(4, 3, 10)
audit(3, 10, 21)
