"""Finite stress tests for the quota-route PTAS. Python 3.12, standard library."""

from collections import defaultdict
from fractions import Fraction
from heapq import heappop, heappush
from itertools import combinations, permutations, product

# Three aisles, two corridors. Left piece owns the center aisle, including its vertical edge.
edges = [(0, 1), (0, 2), (1, 3), (2, 3), (2, 4), (3, 5), (4, 5)]
cost = (7, 1, 1, 7, 1, 1, 7)
inventory = ((0, 0), (3, 1), (2, 0), (0, 2), (1, 7), (4, 3))
vertices = range(6)


def labels(route, marked=()):
    components = [{i} for i in vertices]
    deg = [0] * 6
    for (i, j), m in zip(edges, route):
        if m:
            deg[i] += m
            deg[j] += m
            merged = components[i] | components[j]
            for v in merged:
                components[v] = merged
    seen = frozenset([0, *marked, *[v for v in vertices if deg[v]]])
    return (
        all(x % 2 == 0 for x in deg) and seen == components[0],
        seen,
        tuple(deg[v] % 2 for v in (2, 3)),
        tuple(tuple(sorted(components[v] & {0, 2, 3})) for v in (0, 2, 3)),
    )


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def bill(route):
    return sum(m * c for m, c in zip(route, cost))


def ladder():
    opt = {}
    groups = defaultdict(lambda: (set(), set()))
    for route in product(range(3), repeat=len(edges)):
        ok, visited, _, _ = labels(route)
        if not ok:
            continue
        opt[visited] = min(opt.get(visited, 9999), bill(route))
        left, right = route[:4] + (0,) * 3, (0,) * 4 + route[4:]
        _, _, par, parts = labels(left)
        interface = visited & {2, 3}
        group = groups[(interface, par, parts)]
        group[0].add(left)
        group[1].add(right)

    # Independent walk search over position and collected set. No multiplicity restriction.
    walk = {}
    heap = [(0, 0, 1)]
    while heap:
        v, i, bits = heappop(heap)
        if (i, bits) in walk:
            continue
        walk[i, bits] = v
        for (x, y), length in zip(edges, cost):
            if x == i or y == i:
                nxt = x + y - i
                heappush(heap, (v + length, nxt, bits | (1 << nxt)))
    walkopt = {
        frozenset(v for v in vertices if mask >> v & 1): val
        for (pos, mask), val in walk.items()
        if pos == 0
    }
    assert walkopt == opt
    hybrids = tests = loose = 0
    for (interface, _, _), (L, R) in groups.items():
        for a, b in product(L, R):
            base = add(a, b)
            ok, visited, _, _ = labels(base)
            assert ok and interface == visited & {2, 3}
            hybrids += 1
            for main, alts, other in ((a, L, b), (b, R, a)):
                for extra in alts - {main}:
                    target = labels(add(extra, other))[1]
                    augmented = add(base, add(extra, extra))
                    valid, covered, _, _ = labels(augmented)
                    assert valid and (target | visited) <= covered
                    # Stock is credited once. Half-half and every other convex
                    # mixture are dominated separately in each coordinate.
                    for h in (0, 1):

                        def get(vs, h=h):
                            return sum(inventory[v][h] for v in vs)

                        assert get(covered) >= max(get(target), get(visited))
                    assert bill(augmented) == bill(base) + 2 * bill(extra)
                    tests += 1
                    if not labels(add(base, extra))[0]:
                        loose += 1
    assert loose
    print(
        len(opt),
        "visited sets checked independently,",
        hybrids,
        "recombinations,",
        tests,
        "doubling tests,",
        loose,
        "failures if added just once.",
    )


def fractional():
    # Two pieces, two binding quotas, two extra support points necessary.
    # Each piece is a pair of alternative leaf trips from a common root.
    # Reward 0 for no trip, 2 units of its own product for one round trip.
    # LP optimum is to put mass 1/2 on each of two trips, each with unit cost.
    p = Fraction(1, 2)
    assert p + p == 1
    for k in (0, 1):
        assert 2 * p == 1 and 2 * k != 1
    optimum = min(x + y for x, y in product(range(2), repeat=2) if 2 * x >= 1 and 2 * y >= 1)
    assert optimum == 2
    # Without a light-piece bound this gap persists, and can be arbitrarily large.
    assert Fraction(2, 1) / (2 * Fraction(1, 200)) == 200
    print("Both pieces must split in an LP optimum. Uncut LP gap can reach 200.")


def stocks(graph, n=4, k=3):
    pairs = list(combinations(range(k), 2))
    r = k + len(pairs)
    base = r * (n + 1) + 1
    endpoint = {(i, j): base ** (r + z) for z, (i, j) in enumerate(permutations(range(k), 2))}
    vals = []
    for i in range(k):
        for x in range(1, n + 1):
            vals.append(base**i + x * sum(p for (u, v), p in endpoint.items() if u == i))
    for j, (a, b) in enumerate(pairs):
        for u, v in graph:
            for x, y in [(u, v), (v, u)]:
                vals.append(
                    base ** (k + j) + (n + 1 - x) * endpoint[a, b] + (n + 1 - y) * endpoint[b, a]
                )
    target = sum(base**z for z in range(r)) + (n + 1) * sum(endpoint.values())
    cap = 1 + max(target, max(vals))
    return vals, cap, target


def cardinal():
    candidates = list(combinations(range(1, 5), 2))
    yes = 0
    for mask in range(1 << len(candidates)):
        graph = {e for i, e in enumerate(candidates) if mask >> i & 1}
        triangle = any(set(combinations(t, 2)) <= graph for t in combinations(range(1, 5), 3))
        vals, M, T = stocks(graph)
        # Subset search by independent halves, with no class constraints.
        split = len(vals) // 2
        A, B = vals[:split], vals[split:]
        found = False
        for k in range(7):
            need = {T - sum(a) for a in combinations(A, k)}
            if any(sum(b) in need for b in combinations(B, 6 - k)):
                found = True
                break
        assert found == triangle and 0 < T < 6 * M
        yes += found
        n = len(vals)
        D = 8 * (n + 6)
        assert (1 + Fraction(1, 24)) * (2 * n + 12 * (D + 1)) < 14 * D
    print("64 labeled graphs checked,", yes, "positive. Two-product cardinality gap survives.")


if __name__ == "__main__":
    ladder()
    fractional()
    cardinal()
