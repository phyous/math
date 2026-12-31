"""Exhaust small uncompressed instances with uniform capacity and bypasses."""

from itertools import combinations
from math import gcd


def trial(a, b, yes, bypass):
    assert a > b > 0 and gcd(a, b) == 1
    # Two exterior hubs and one midpoint. The old split set is {0,2}
    # or {0,1,2}. Equalizing the source currents multiplies all gaps by a-b.
    D = 2 * a * b * (a - b)
    T = [D // 2, D, D // 2]
    L = D + 1
    C = b * L + D
    loads = [0, b, b, b]
    edges = []

    def path(s, t, l):
        for w in l:
            i = len(loads)
            loads.append(w)
            edges.append((s, i, 1))
            s = i
        edges.append((s, t, 1))

    for h in range(3):
        q = (D - T[h]) // (a - b)
        assert (a - b) * q == D - T[h]
        path(0, h + 1, [b] * (L - 1 - q) + [a] * q)
    path(1, 2, [a] * (D // a))
    aux = []
    for g in [1, 1] if yes else [2]:
        g *= a - b
        aux.extend([b] + [a] * (b * (g - 1)) + [b] * (a - 1))
    assert sum(aux) == D
    path(2, 3, aux)
    n = len(loads)
    assert sum(loads) == 3 * C
    R = 4 * (n - 1) * C * C
    if bypass:
        edges.extend((0, h, R) for h in range(1, 4))
    seen = valid = cheap = 0
    best = None
    for omitted in combinations(range(len(edges)), len(edges) - n + 1):
        adj = [[] for _ in loads]
        for i, (u, v, r) in enumerate(edges):
            if i in omitted:
                continue
            adj[u].append((v, r))
            adj[v].append((u, r))
        parent = {0: None}
        seq = [0]
        for u in seq:
            for v, r in adj[u]:
                if v in parent:
                    continue
                parent[v] = (u, r)
                seq.append(v)
        if len(seq) != n:
            continue
        seen += 1
        f = loads[:]
        loss = 0
        for v in seq[:0:-1]:
            if f[v] > C:
                break
            u, r = parent[v]
            loss += r * f[v] ** 2
            f[u] += f[v]
        else:
            valid += 1
            cheap += loss < R
            best = min(loss, best) if best is not None else loss
    print(a, b, int(yes), int(bypass), n, "trees,legal,cheap,best,R", seen, valid, cheap, best, R)
    assert bool(valid) == (yes or bypass) and cheap == int(yes)


if __name__ == "__main__":
    for a, b in [(2, 1), (3, 1), (3, 2), (5, 3)]:
        for yes in [False, True]:
            trial(a, b, yes, False)
            if a == 2:
                trial(a, b, yes, True)
