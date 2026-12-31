"""Exact checks for minimum loss explanations. Run with Python 3.10+."""
from itertools import combinations, product
from functools import lru_cache
from random import Random


def explain(a, loser, price=None):
    """Return minimum size, secondary cost, sparse support X and witnessing set.
    Input a[i][j] is the number of i-over-j results, a has zero diagonal.
    Each ordered pair may carry its own secondary price per retained result.
    """
    m, n = len(a), a[0][1] + a[1][0]
    D = n * (m - 1)
    s = list(map(sum, a))
    l, t = loser, s[loser]
    V = tuple(i for i in range(m) if i != l)
    stronger = [i for i in V if s[i] > t]
    if not stronger:
        raise ValueError("The target is a co-winner.")
    losses = [(i, l) for i in V]
    if price is None:
        price = [[0] * m for _ in a]
    result = None

    def consider(K, fixed, free):
        nonlocal result
        X = {(i, j): a[i][j] for i, j in fixed if a[i][j]}
        left = L - sum(X.values())
        for i, j in sorted(free, key=lambda e: price[e[0]][e[1]]):
            v = min(a[i][j], left)
            if v:
                X[i, j] = v
                left -= v
        assert not left
        cost = sum(price[i][j] * v for (i, j), v in X.items())
        if result is None or cost < result[1]:
            result = L, cost, X, tuple(K)

    if 2 * t < D:
        L = D // 2 + 1
        consider(V, [], losses)
        if m == 3:
            for i in stronger:
                j = next(j for j in V if j != i)
                if a[i][l] == n and a[i][j]:
                    consider((i,), [(i, l)], [(i, j)])
    else:
        M = max(a[i][l] for i in stronger)
        save = M
        for x in V:
            if 2 * s[x] < m * D - 2 * (m - 1) * t:
                b = n - (m - 2) * (2 * t - D) // 2 - a[x][l]
                save = max(save, b)
        L = D + 1 - save
        for i in stronger:
            if a[i][l] == save:
                free = [(j, l) for j in V if j != i]
                free += [(i, j) for j in V if j != i]
                consider((i,), [(i, l)], free)
        # All remaining minimum supports use every loss. Test complements
        # and, only in small tournaments, complements of two rivals.
        for r in ([1, 2] if m <= 7 else [1]):
            k = len(V) - r
            if k < 2:
                continue
            for out in combinations(V, r):
                K = [i for i in V if i not in out]
                y = sum(a[i][l] for i in K)
                gap = k * t + 1 - n * k * (k - 1) // 2 - y
                if sum(s[i] for i in K) > k * t and L == D - t + gap:
                    consider(K, losses, [(i, j) for i in K for j in out])
    assert result
    size, cost, X, K = result
    k = len(K)
    assert sum(X.values()) == size
    assert all(0 < v <= a[i][j] for (i, j), v in X.items())
    d = sum(v for (i, j), v in X.items() if j == l)
    e = sum(v for (i, j), v in X.items() if i in K and j not in K)
    assert e + n * k * (k - 1) // 2 > k * (D - d)
    return result


def exhaustive(m, n):
    """Label the target zero by symmetry. All completions, no cut criterion."""
    edges = tuple(combinations(range(m), 2))
    rng = Random(231 * m + n)
    price = [[rng.randrange(-6, 11) for _ in range(m)] for _ in range(m)]

    @lru_cache(None)
    def canwin(partial):
        scores = [0] * m
        for u, ((i, j), (x, y)) in enumerate(zip(edges, partial)):
            if x + y < n:
                return any(canwin(partial[:u] + ((z, n - z),) + partial[u + 1:])
                           for z in range(x, n - y + 1))
            scores[i] += x
            scores[j] += y
        return scores[0] == max(scores)

    count = losses = 0
    options = [list(product(range(x + 1), range(n - x + 1))) for x in range(n + 1)]
    for outcomes in product(range(n + 1), repeat=len(edges)):
        a = [[0] * m for _ in range(m)]
        for (i, j), x in zip(edges, outcomes):
            a[i][j], a[j][i] = x, n - x
        if sum(a[0]) == max(map(sum, a)):
            continue
        losses += 1
        best = (m * m * n, 0)
        for P in product(*(options[x] for x in outcomes)):
            count += 1
            if not canwin(P):
                cost = sum(price[i][j] * x + price[j][i] * y
                           for (i, j), (x, y) in zip(edges, P))
                best = min(best, (sum(x + y for x, y in P), cost))
        got = explain(a, 0, price)
        assert got[:2] == best, (a, best, got)
        X = got[2]
        assert not canwin(tuple((X.get((i, j), 0), X.get((j, i), 0)) for i, j in edges))
    canwin.cache_clear()
    return losses, count


def all_cuts(a, l, price):
    """Try all rival sets. Buy the largest possible cut contribution per unit.
    For a fixed set and budget, minimum price may trade more expensive
    contributions against slack. For this test compare cardinalities alone.
    """
    n, m = sum((a[0][1], a[1][0])), len(a)
    V = [i for i in range(m) if i != l]
    L = n * m * m
    for k in range(1, m):
        for K in combinations(V, k):
            wanted = k * n * (m - 1) + 1 - n * k * (k - 1) // 2
            used = 0
            pairs = [((k if j == l else 0) + int(i in K and j not in K), a[i][j])
                     for i in V for j in range(m)]
            for rate, cnt in sorted(pairs, reverse=True):
                if not rate:
                    break
                take = min(cnt, (wanted + rate - 1) // rate)
                used += take
                wanted -= take * rate
                if wanted <= 0:
                    L = min(L, used)
                    break
    assert explain(a, l, price)[0] == L


def cyclic(m, n):
    """Reverse one edge among the target's out-neighbours."""
    h = (m - 1) // 2
    a = [[n * int(0 < (j - i) % m <= h) for j in range(m)] for i in range(m)]
    a[1][2], a[2][1] = 0, n
    return a


def main():
    totals = [exhaustive(m, n) for m, n in
              [(2, 4), (3, 1), (3, 2), (3, 4), (4, 1), (4, 2), (5, 1)]]
    print("Full losses and submatrices checked by completions:", tuple(map(sum, zip(*totals))))
    rng = Random(8429)
    for i in range(200):
        m = rng.randrange(5, 11)
        n = rng.choice((1, 2, 7, 38, 10**40 + 7))
        a = [[0] * m for _ in range(m)]
        for b, c in combinations(range(m), 2):
            a[b][c] = rng.randrange(n + 1)
            a[c][b] = n - a[b][c]
        s = list(map(sum, a))
        targets = [j for j in range(m) if s[j] < max(s)]
        if targets:
            l = max(targets, key=s.__getitem__)
            all_cuts(a, l, [[rng.randrange(-40, 51) for _ in row] for row in a])
    for m in range(5, 26, 2):
        for n in [1, 4, 100, 10**80]:
            a = cyclic(m, n)
            size, _, X, K = explain(a, 0)
            assert size == n * (m - 2) + 1 and len(K) == m - 2
            assert max(a[i][0] for i in range(m) if sum(a[i]) > sum(a[0])) == 0
    for n in [1, 2, 73]:
        a = [[0, n, 0], [0, 0, n-1], [n, 1, 0]]
        assert explain(a, 0)[0] == n+1
    a = [[int(i < j) for j in range(4)] for i in range(4)]
    assert explain(a, 2)[0] == 2
    print("All-cut tests and sharp saving examples passed.")


if __name__ == '__main__':
    main()
