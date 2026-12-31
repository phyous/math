"""Build the abstract graph, discard all edge labels, and enumerate embedded cubes."""

from collections import Counter
from itertools import permutations
from math import comb


def graph(n):
    N = 2 * n
    allowed = {x for x in range(1 << N) if abs(x.bit_count() - n) == 1}
    flips = [(1 << j) | (1 << ((j + 1) % N)) for j in range(N)]
    return {x: {x ^ f for f in flips if x ^ f in allowed} for x in allowed}


def add_axis(adj, cube, y):
    # The new side must complete squares across every old edge.
    side = [y]
    used = set(cube) | {y}
    for i in range(1, len(cube)):
        b = i & -i
        possible = (adj[cube[i]] & adj[side[i - b]]) - {cube[i - b]}
        assert len(possible) <= 1
        if not possible:
            return
        z = possible.pop()
        if z in used:
            return
        rest = i - b
        while rest:
            j = rest & -rest
            if z not in adj[side[i - j]]:
                return
            rest -= j
        side.append(z)
        used.add(z)
    return cube + tuple(side)


def rooted(adj, root):
    result = Counter()
    neighbors = sorted(adj[root])

    def grow(cube, start, r):
        result[r] += 1
        for j in range(start, len(neighbors)):
            side = add_axis(adj, cube, neighbors[j])
            if side:
                grow(side, j + 1, r + 1)

    grow((root,), 0, 0)
    return result


def choose(n, r):
    return comb(n, r) if 0 <= r <= n else 0


def formula(n, r):
    N = 2 * n
    if r >= N:
        return 0
    total = N * choose(N - r, r) // (N - r) * 2 * choose(N - 2 * r, n - r - 1)
    for b, options in [(2, [0]), (3, [0, 1]), (4, [1])]:
        m = r - b + 1
        for e in options:
            total += N * choose(N - b - m, m) * choose(N - b - 2 * m, n - 1 - m - e)
    return total


def test(n):
    N = 2 * n
    adj = graph(n)
    total = Counter()
    profile = Counter()
    for root in adj:
        row = rooted(adj, root)
        total.update(row)
        a = [(root >> j & 1) == (root.bit_count() < n) for j in range(N)]
        assert sum(a) == n - 1
        pairs = [i for i in range(N) if a[i - 1] and a[i]]
        expected = 2 * (2 - len({i % 2 for i in pairs}))
        assert row[n + 1] == expected
        profile[row[n + 1], len(pairs)] += 1
    for r in range(N + 1):
        assert total[r] == (1 << r) * formula(n, r)
    assert profile[4, 0] == 2 * n * n
    for t in range(1, n):
        assert profile[2, t] == 4 * n * choose(n, 2 * t + 1)
    counts = [total[r] >> r for r in range(n + 2)]
    assert counts[-2:] == [N * (n * n - n + 1), N]
    print(f"{N} creases, from points to largest cubes: {counts}")


def exception():
    a = graph(2)
    u = [x for x in a if (x & 5).bit_count() % 2 == 0]
    v = set(a) - set(u)
    assert len(u) == len(v) == 4 and all(a[x] == v for x in u)
    # Deleting any perfect matching of K4,4 gives the abstract cube.
    seen = {frozenset(zip(u, p)) for p in permutations(v)}
    assert len(seen) == 24
    print("Four-crease exception: 24 ordinary 3-cubes by matching deletion")


if __name__ == "__main__":
    exception()
    for n in [3, 4, 5, 6]:
        test(n)
