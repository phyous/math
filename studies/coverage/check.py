"""Worst-case one-hop coverage, exact census and constructive replay."""

from functools import cache
from itertools import combinations
from random import Random


def target(n, k):
    if k >= n // 2:
        return n
    return min(3 * k, 2 * k + (n + 4) // 5, n // 2 + k)


def refined(n, k, miss):
    # Exact form of the matching refinement when k/n is between 1/3 and 1/2.
    if 3 * k < n or 2 * k >= n:
        return target(n, k)
    return max(target(n, k), min(n, k + (n * n + (4 * k - n) * miss) // (2 * n)))


def census(g):
    n = len(g)
    hood = [(1 << i) + sum(1 << j for j in l) for i, l in enumerate(g)]
    values = [0] * (n + 1)
    bits = [0] * (1 << n)
    for mask in range(1, len(bits)):
        sel = mask.bit_count()
        b = mask & -mask
        bits[mask] = bits[mask - b] | hood[b.bit_length() - 1]
        values[sel] = max(values[sel], bits[mask].bit_count())

    @cache
    def match(mask):
        if mask == 0:
            return 0
        low = mask & -mask
        v = low.bit_length() - 1
        left = mask - low
        val = match(left)
        for w in g[v]:
            if left & (1 << w):
                val = max(val, 1 + match(left - (1 << w)))
        return val

    missed = n - 2 * match((1 << n) - 1)
    assert all(value >= refined(n, k, missed) for k, value in enumerate(values))
    return values


def key(g):
    def rooted(x, p):
        return tuple(sorted(rooted(v, x) for v in g[x] if v != p))

    return min(rooted(x, -1) for x in range(len(g)))


def expand(trees):
    new = {}
    for g in trees:
        n = len(g)
        for v in range(n):
            h = [row[:] for row in g] + [[v]]
            h[v].append(n)
            new[key(h)] = h
    return list(new.values())


def run_census():
    trees = [[[]]]
    for n, quantity in enumerate([2, 3, 6, 11, 23, 47, 106, 235, 551, 1301], start=4):
        while len(trees[0]) < n:
            trees = expand(trees)
        table = list(map(census, trees))
        grid = [min(col) for col in zip(*table)]
        assert grid == [target(n, k) for k in range(n + 1)]
        print("n", n, "trees", len(trees), "exact profile", grid[: n // 2 + 1])

    # Include all connected labeled six-vertex graphs with extra edges.
    n = 6
    pairs = list(combinations(range(n), 2))
    connected = 0
    for mask in range(1 << len(pairs)):
        if mask.bit_count() < 5:
            continue
        g = [[] for _ in range(n)]
        for b, (i, j) in enumerate(pairs):
            if (mask >> b) & 1:
                g[i].append(j)
                g[j].append(i)
        todo = [0]
        found = {0}
        for x in todo:
            for y in g[x]:
                if y not in found:
                    todo.append(y)
                    found.add(y)
        if len(found) == n:
            census(g)
            connected += 1
    print("Connected labeled graphs on six vertices", connected)
    assert connected == 26704


def partition(g):
    # Cut edges with at least three vertices on each side.
    groups = []
    remain = [set(range(len(g)))]
    while remain:
        part = remain.pop()
        start = min(part)
        parent = {start: -1}
        seq = [start]
        for v in seq:
            for u in g[v]:
                if u in part and u not in parent:
                    parent[u] = v
                    seq.append(u)
        sub = {v: {v} for v in part}
        for v in reversed(seq[1:]):
            if 3 <= len(sub[v]) <= len(part) - 3:
                remain.extend((sub[v], part - sub[v]))
                break
            sub[parent[v]].update(sub[v])
        else:
            for v in part:
                center = set(g[v]) & part
                small = [u for u in center if len(set(g[u]) & part) == 1]
                large = sorted(center - set(small))
                if (
                    len(center) >= 2
                    and len(part) == 1 + len(small) + 2 * len(large)
                    and all(len(set(g[u]) & part) == 2 for u in large)
                ):
                    groups.append((v, small, large))
                    break
            else:
                raise AssertionError("No block center")
    return groups


def constructive(g, k):
    groups = partition(g)
    S = {v for v, _, _ in groups[:k]}
    pure = sorted((len(seq), v, seq) for v, small, seq in groups if not small)
    for cost, v, seq in pure:
        if len(S) + cost - 1 > k:
            break
        S.remove(v)
        S.update(seq)
    seen = set(S)
    for v in S:
        seen.update(g[v])
    for v in range(len(g)):
        if v not in seen and len(S) < k:
            S.add(v)
            seen.update([v, *g[v]])
    return len(seen), sum(1 if not short else len(short) - 1 for _, short, _ in groups)


def sample():
    rng = Random(322)
    cnt = 0
    for _ in range(460):
        n = rng.randint(30, 240)
        g = [[] for _ in range(n)]
        for v in range(1, n):
            w = rng.randrange(v)
            g[v].append(w)
            g[w].append(v)
        for k in (n // 4, (n + 2) // 3, (3 * n + 7) // 8, (n - 2) // 2):
            got, unmatched = constructive(g, k)
            assert got >= refined(n, k, unmatched)
            cnt += 1
    print(cnt, "constructive runs checked against the block-matching bound")


if __name__ == "__main__":
    run_census()
    sample()
