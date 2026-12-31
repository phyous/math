"""Build graph complements, enumerate every triangle, test every possible slide."""

from collections import defaultdict
from itertools import combinations, pairwise


def grid(q, d):
    rows = [()]
    for _ in range(d):
        rows = [x + (j,) for j in range(q) for x in (rows if j % 2 == 0 else rows[::-1])]
    return rows


def lifted(q, d, norm=True):
    B = 2 * q
    vectors = grid(q, d)

    def lab(x):
        return sum(v * B**i for i, v in enumerate(x)) + (
            sum(v * v for v in x) * B**d if norm else 0
        )

    assert all(sum(abs(x - y) for x, y in zip(u, v)) == 1 for u, v in pairwise(vectors))
    M = (2 * d * (q - 1) ** 2 + 1) * B**d if norm else B**d
    return M, list(map(lab, vectors))


def simple(s):
    return s * s, [x for i in range(s) for x in [i, i * s]]


def labels(path):
    return [
        (path[j], path[j + 1]) if j % 2 == 0 else (path[j + 1], path[j])
        for j in range(len(path) - 1)
    ]


def build(M, path, links=True):
    D, E = path[::2], path[1::2]
    allowed = labels(path)
    assert len(set(D)) == len(D) and len(set(E)) == len(E)
    assert max(D) + max(E) < M
    sums = {a + b for a, b in allowed}
    h = [set() for _ in range(3 * M + 6 * (M - 1) * links)]

    def edge(x, y):
        assert x != y
        h[x].add(y)
        h[y].add(x)

    def endpoint(i, pair):
        d, e = pair
        return ((i - d) % M, 2 * M + (i + e) % M)

    for i in range(M):
        for d in D:
            edge((i - d) % M, M + i)
        for e in E:
            edge(M + i, 2 * M + (i + e) % M)
        for f in sums:
            edge(i, 2 * M + (i + f) % M)
    if links:
        for i in range(M - 1):
            a = 3 * M + 6 * i
            chain = (*endpoint(i, allowed[-1]), *range(a, a + 6), *endpoint(i + 1, allowed[0]))
            for j, u in enumerate(chain):
                for v in chain[j + 1 : j + 3]:
                    edge(u, v)
    return h


def actual(h):
    # Enumerate all independent triples in the host by intersections in its complement.
    bank = defaultdict(list)
    vertices = []
    for u, row in enumerate(h):
        for v in row:
            if v > u:
                for w in row & h[v]:
                    if w > v:
                        assert not row & h[v] & h[w], "host has an independent four-set"
                        j = len(vertices)
                        vertices.append([u, v, w])
                        for a, b in ((u, v), (u, w), (v, w)):
                            bank[a, b].append((j, u + v + w - a - b))
    # A move needs a shared pair and complementary third vertices.
    adj = [set() for _ in vertices]
    for hits in bank.values():
        for (i, x), (j, y) in combinations(hits, 2):
            if y not in h[x]:
                adj[i].add(j)
                adj[j].add(i)
    return adj


def test(M, path):
    h = build(M, path)
    adj = actual(h)
    ends = [i for i, row in enumerate(adj) if len(row) == 1]
    assert len(ends) == 2 and all(1 <= len(row) <= 2 for row in adj)
    seen = {ends[0]}
    prev = None
    here = ends[0]
    while here != ends[1]:
        (there,) = adj[here] - {prev}
        assert there not in seen
        seen.add(there)
        prev, here = here, there
    assert len(seen) == len(adj) == M * (len(path) - 1) + 8 * (M - 1)
    print(f"host {len(h)}, states {len(adj)}, exact distance {len(seen) - 1}")
    return len(seen) - 1


def negative():
    M, path = lifted(3, 2, False)
    h = build(M, path, False)
    adj = actual(h)
    expect = M * (len(path) - 1)
    assert len(adj) > expect and max(map(len, adj)) > 2
    print(f"No squared-norm digit: {len(adj)} triangles instead of {expect}, branches present")


def check_large(q, d):
    M, path = lifted(q, d)
    # Count only intended representations by directly testing every pair sum.
    allowed = set(labels(path))
    sums = {a + b for a, b in allowed}
    actual = {(a, b) for a in path[::2] for b in path[1::2] if (a + b) % M in sums}
    assert allowed == actual and len(allowed) == len(sums) == len(path) - 1
    print(f"q={q}, d={d}, all {len(path[::2]) * len(path[1::2])} offsets checked")


if __name__ == "__main__":
    for s in (2, 3, 9, 16, 32):
        test(*simple(s))
    for q, d in [(2, 2), (2, 3), (3, 2), (4, 2)]:
        test(*lifted(q, d))
    negative()
    check_large(5, 5)
