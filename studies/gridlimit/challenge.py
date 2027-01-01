"""Independent combinatorial certificates. Does not import the field calculation."""

from itertools import product
from math import isqrt
from random import Random


def sparse(G, k):
    # For fixed left subset of size a>=2, optimize |E|-k|V| by
    # including every right vertex of degree > k. A single left
    # vertex gives a star and is always sparse for k=2,3.
    masks = {}
    for i, j in G:
        masks[j] = masks.get(j, 0) | (1 << i)
    for selected in range(1 << max(1, max(i + 1 for i, j in G))):
        a = selected.bit_count()
        if a < 2:
            continue
        weight = sum(
            max(0, (selected & mask).bit_count() - k) for mask in masks.values()
        )
        if weight > k * a - (2 * k - 1):
            return False
    return True


def tree_partition(G, n, m, marked, rng):
    # An extra incidence-only copy MUST be in the forest.
    candidates = sorted(G)
    for _ in range(2000):
        rng.shuffle(candidates)
        block = list(range(n + m))
        chosen = []
        for a, b in [marked] + candidates:
            u, v = block[a], block[n + b]
            if u != v:
                chosen.append((a, b))
                block = [u if w == v else w for w in block]
        if len(chosen) != n + m - 1:
            continue
        L = G - set(chosen[1:])
        if sparse(L, 2):
            return chosen, L
    raise AssertionError("partition search exhausted")


def verify():
    ncert = 0
    rng = Random(773)
    cases = [
        (5, 5, []),
        (4, 7, []),
        (4, 8, [(0, 0)]),
        (5, 6, [(0, 0), (0, 1)]),
        (5, 6, [(0, 0), (1, 0)]),
        (5, 6, [(0, 0), (1, 1)]),
    ]
    for n, m, holes in cases:
        G = set(product(range(n), range(m))) - set(holes)
        assert sparse(G, 3) and len(G) == 3 * (n + m) - 5, "one below obstruction"
        for e in sorted(G):
            tree, L = tree_partition(G, n, m, e, rng)
            assert tree[0] == e and e in L, "forest-only copy"
            assert L | set(tree) == G and L & set(tree) == {e}, (
                "all originals used exactly once"
            )
            assert len(L) == 2 * (n + m) - 3 and sparse(L, 2), (
                "plane rigidity certificate"
            )
            # A separate connectivity check
            reached = {0}
            for _ in range(n + m):
                for i, j in tree:
                    if i in reached or n + j in reached:
                        reached.update((i, n + j))
            assert len(reached) == n + m and len(tree) + 1 == n + m, "spanning tree"
            ncert += 1
    return ncert


def erasures():
    # Independent discrete optimization over BLOCK lists. Each block
    # contributes cost 3v-5+d and d deleted edges to the optimum.
    cost = [0]
    for d in range(1, 301):
        single = next(
            v for v in range(2, 1000) if (v // 2) * (v - v // 2) >= 3 * v - 5 + d
        )
        best = min([3 * single - 5 + d] + [cost[a] + cost[d - a] for a in range(1, d)])
        cost.append(best)
        t = d - 1
        v = 7 + isqrt(4 * t + 19)
        assert best == 3 * v - 4 + t, "robust deletion optimum"
        assert all(cost[a] + cost[d - a] > best for a in range(1, d)), (
            "no ties with several blocks"
        )
    return cost[1:]


def complete():
    # Check the maximal retained sparse set directly in each small complete grid.
    for n in range(1, 9):
        for m in range(n, 17):
            retained = set()
            full = set(product(range(n), range(m)))
            for e in sorted(full):
                if sparse(retained | {e}, 3):
                    retained.add(e)
            robust = max(0, n * m - 3 * (n + m) + 5)
            assert len(full - retained) == robust, "complete-grid deletion cost"
            assert (robust == 0) == sparse(full, 3), "sparsity agreement"


if __name__ == "__main__":
    costs = erasures()
    assert costs[:4] == [29, 30, 34, 35], "first four erasure costs"
    complete()
    print(
        verify(),
        "marked partitions. Costs at 0..3 and 299 erasures",
        costs[:4],
        costs[-1],
    )
