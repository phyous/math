"""Validate the switching construction using independent small-instance tests.

Python standard library. No numerical optimization, floating point, or external
network data. Cases too large for literal expansion are checked at their
mathematically derived load-balance interfaces.
"""

from collections import Counter
from itertools import combinations, pairwise, product
from typing import NamedTuple


class Link(NamedTuple):
    tail: int
    head: int
    w: int
    allowed: tuple[int, ...]


def link(tail, head, w, raw, guard):
    choices = (0, *sorted(w * guard + x for x in raw), 2 * w * guard)
    assert all(x < y for x, y in pairwise(choices))
    return Link(tail, head, w, choices)


def instance(k, n, relations):
    """Labels 0,...,n-1. Each relation is a set of allowed pairs."""
    m = len(relations)
    M = n + 1
    B = 1 + (2 * k + 1) * M * n

    def code(z):
        return z + B * z * z

    G = 1 + 4 * m * (1 + M) * code(n - 1)
    mult = Counter()
    edges = []
    bank = k + m
    for j, ((u, v), ok) in enumerate(relations.items(), k):
        assert u < v
        edges.append(link(j, u, 1, (code(x) for x in range(n)), G))
        edges.append(link(j, v, 2, (M * code(x) for x in range(n)), G))
        edges.append(link(bank, j, 4, (code(x) + M * code(y) for x, y in ok), G))
        mult[u] += 1
        mult[v] += M
    for u in range(k):
        assert mult[u] > 0
        edges.append(link(u, bank, 1, (mult[u] * code(x) for x in range(n)), G))
    P = layout(k + m + 1, edges)
    assert P["rank"] == 3 * m + k
    return P


def layout(h, edges):
    targets = [0] * h
    leaves = 0
    cap = 0
    for e in edges:
        length = len(e.allowed)
        size = e.allowed[-1]
        assert size % 2 == 0
        targets[e.head] += size // 2
        targets[e.tail] += size // 2
        leaves += size - length + 1
        cap += length * size * size
    L = cap + 1
    b = max(targets) + 1
    pad = [b - 1 - d for d in targets]
    leaves += sum(pad)
    lower = leaves + h * (L * b * b + b * L * (L - 1) + L * (L - 1) * (2 * L - 1) // 6)
    return {
        "edges": edges,
        "h": h,
        "targets": targets,
        "L": L,
        "b": b,
        "rank": len(edges),
        "n": 1 + h * (b + L - 1),
        "pad": pad,
        "threshold": lower + cap,
    }


def count_balanced(P, k):
    """Check all incident transfers at each pair node. Both extreme cuts
    participate. No filter on whether a transfer code is a valid label.
    The last transfer at a color is forced by its total load, if allowed."""
    edges = P["edges"]
    triples = []
    for j in range(P["h"] - k - 1):
        a, b, c = edges[3 * j : 3 * j + 3]
        X, Y, Z = a.allowed, b.allowed, c.allowed
        options = []
        for x, y, z in product(X, Y, Z):
            if X[-1] - x + Y[-1] - y + z == P["targets"][j + k]:
                options.append((a.head, x, b.head, y, Z[-1] - z))
        triples.append(options)
    count = 0
    for parts in product(*triples):
        incoming = [0] * k
        bank = 0
        for i, x, j, y, z in parts:
            incoming[i] += x
            incoming[j] += y
            bank += z
        for color, edge in enumerate(edges[-k:]):
            moved = incoming[color] + edge.allowed[-1] - P["targets"][color]
            if moved not in edge.allowed:
                break
            bank += moved
        else:
            assert bank == P["targets"][-1]
            count += 1
    return count


def direct(k, n, R):
    return sum(
        all((x[i], x[j]) in legal for (i, j), legal in R.items())
        for x in product(range(n), repeat=k)
    )


def controls():
    pairs = list(combinations(range(3), 2))
    options = [
        [(i, j) for i, j in product(range(2), repeat=2) if mask & (1 << (2 * i + j))]
        for mask in range(16)
    ]
    hist = Counter()
    for rel in product(options, repeat=len(pairs)):
        R = dict(zip(pairs, rel))
        P = instance(3, 2, R)
        x = direct(3, 2, R)
        assert x == count_balanced(P, 3)
        hist[x] += 1
    print(
        "All three-color binary cases:",
        sum(hist.values()),
        "solution histogram:",
        sorted(hist.items()),
    )
    # A single average would wrongly let 0 and 2 stand in for two copies of 1.
    # Two edges oriented left-to-right, center vertex 0.
    R = {(0, 1): [(0, 0)], (0, 2): [(2, 0)]}
    assert direct(3, 3, R) == count_balanced(instance(3, 3, R), 3) == 0
    assert 0 + 2 == 2 * 1 and 0**2 + 2**2 != 2 * 1**2
    # Asymmetric orientation and four distinct labels.
    R = {
        (0, 1): [(0, 3), (3, 3)],
        (1, 2): [(3, 2), (0, 0)],
        (2, 3): [(2, 3), (2, 0)],
        (0, 3): [(3, 0), (3, 3)],
    }
    assert direct(4, 4, R) == count_balanced(instance(4, 4, R), 4) == 2


def materialize(P):
    """Expand to an ordinary simple graph, every line and nonroot demand 1."""
    edges = []
    center_cut = []
    root = P["h"]
    nxt = root + 1
    for v in range(root):
        end = root
        for _ in range(P["L"] - 1):
            edges.append((end, nxt))
            end, nxt = nxt, nxt + 1
        edges.append((end, v))
        for _ in range(P["pad"][v]):
            edges.append((v, nxt))
            nxt += 1
    for e in P["edges"]:
        prev = e.head
        for x, y in zip(e.allowed, e.allowed[1:]):
            if x * 2 == e.allowed[-1]:
                center_cut.append(len(edges))
            edges.append((prev, nxt))
            prev, nxt = nxt, nxt + 1
            for _ in range(y - x - 1):
                edges.append((prev, nxt))
                nxt += 1
        edges.append((prev, e.tail))
    assert nxt == P["n"] and len(edges) - nxt + 1 == P["rank"]
    assert len({tuple(sorted(e)) for e in edges}) == len(edges)
    return root, edges, tuple(center_cut)


def loss(n, root, edges, removed):
    """Sum true squared subtree cardinalities. Reject disconnected subgraphs."""
    assert len(edges) - len(removed) == n - 1
    adj = [[] for _ in range(n)]
    for i, (a, b) in enumerate(edges):
        if i not in removed:
            adj[a].append(b)
            adj[b].append(a)
    pred = [-1] * n
    pred[root] = root
    bfs = [root]
    for u in bfs:
        for v in adj[u]:
            if pred[v] < 0:
                pred[v] = u
                bfs.append(v)
    if len(bfs) != n:
        return None
    sizes = [1] * n
    for u in reversed(bfs[1:]):
        sizes[pred[u]] += sizes[u]
    return sum(sizes[i] * sizes[i] for i in bfs[1:])


def census():
    for yes in (False, True):
        avail = (0, 1, 2) if yes else (0, 2)
        P = layout(3, [Link(0, 1, 1, avail), Link(0, 2, 1, (0, 1, 2))])
        root, edges, middle = materialize(P)
        accepted = []
        best = None
        trees = 0
        for cut in combinations(range(len(edges)), P["rank"]):
            val = loss(P["n"], root, edges, cut)
            if val is not None:
                trees += 1
                best = val if best is None else min(val, best)
                if val <= P["threshold"]:
                    accepted.append(cut)
        assert accepted == ([middle] if yes else [])
        print(
            "Expanded balance test:",
            P["n"],
            "vertices,",
            trees,
            "trees,",
            len(accepted),
            "below or at threshold. Best and threshold:",
            best,
            P["threshold"],
        )
    P = instance(2, 1, {(0, 1): [(0, 0)]})
    root, edges, middle = materialize(P)
    val = loss(P["n"], root, edges, middle)
    assert val <= P["threshold"]
    print(
        "Literal two-color graph:",
        P["n"],
        "vertices,",
        len(edges),
        "edges. Loss and threshold:",
        val,
        P["threshold"],
    )


if __name__ == "__main__":
    controls()
    census()
