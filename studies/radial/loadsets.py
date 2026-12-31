# /// script
# requires-python = ">=3.12"
# dependencies = ["networkx==3.7"]
# ///
"""Two demand values, run decomposition and capacitated integer flow.

Costs and currents in the tests use exact integers. No numerical tolerances.
"""

import itertools as it
from math import gcd
from random import Random

import networkx as nx


def switches(allowed, a, b):
    """Replace one list by two, using increments only a or b."""
    assert a > b > 0 and gcd(a, b) == 1 and allowed[0] == 0
    base = a * b
    first = range(0, allowed[-1] * base + 1, a)
    second = [0]
    for x, y in it.pairwise(allowed):
        # a copies of b. The a-steps are taken inside the detour.
        assert x < y
        for w in [b] + [a] * (b * (y - x - 1)) + [b] * (a - 1):
            second.append(second[-1] + w)
    return first, second


def raised(cost, L):
    """Depth indices of bumps having prescribed sum."""
    assert 0 <= cost <= L * (L - 1) // 2
    take = set()
    for i in range(L - 1, 0, -1):
        if cost >= i:
            cost -= i
            take.add(i)
    assert not cost
    return take


def design(a, b, targets, U):
    gap = a - b
    span = max(targets) - min(targets)
    L = (max(U, 2 * span + 1) // gap + 1) * gap
    return L, [raised(L * (max(targets) - t) // gap, L) for t in targets]


def gradients(a, b, targets, U):
    L, bumps = design(a, b, targets, U)
    energy = 0
    common = None
    for t, H in zip(targets, bumps):
        flow = t + b
        cost = 0
        total = 0
        for j in range(L, 0, -1):
            cost += flow * flow
            total += flow
            if j > 1:
                flow += a if j - 1 in H else b
        if common is None:
            common = total
        assert total == common == L * (max(targets) + b) + b * L * (L - 1) // 2
        energy += cost
    return L, energy


def literal(a, b, allowed):
    # A triangle of hubs including the intermediate hub, joined to a source.
    # Every tree omits two edges. For every omission compute its cost directly.
    f, g = switches(allowed, a, b)
    D = f[-1]
    U = (len(f) + len(g)) * D**2
    L, boost = design(a, b, [D // 2, D, D // 2], U)
    _, base = gradients(a, b, [D // 2, D, D // 2], U)
    d = [0, b, b, b]
    E = []

    def path(i, j, dem):
        v = i
        for x in dem:
            w = len(d)
            d.append(x)
            E.append((v, w))
            v = w
        E.append((v, j))

    for v, s in enumerate(boost, 1):
        path(0, v, [a if j in s else b for j in range(1, L)])
    for u, v, z in [(2, 1, f), (3, 2, g)]:
        path(u, v, [y - x for x, y in it.pairwise(z)])
    assert len(E) == len(d) + 1
    assert len(set(tuple(sorted(e)) for e in E)) == len(E)
    assert min(sum(v in e for e in E) for v in range(len(d))) >= 2
    # A viewer at each end sees its assigned share. Reversing both list
    # paths reflects the label convention and does not affect this check.
    # For a pair of cuts on distinct paths the nodes compressed to a tree
    # are the four hubs including the source. Prefixes become fixed loads.
    paths = []
    for i, (u, v) in enumerate([(0, 1), (0, 2), (0, 3), (2, 1), (3, 2)]):
        start = sum(len(p[2]) for p in paths)
        ell = L if i < 3 else (len(f) if i == 3 else len(g))
        ep = E[start : start + ell]
        assert ep[0][0] == u and ep[-1][1] == v
        # Prefix-sum, its sum, and the sum of its squares.
        p = [0] + list(it.accumulate(d[h] for _, h in ep[:-1]))
        paths.append((u, v, p, sum(p), sum(x * x for x in p)))
    wins = trials = 0
    for i, j in it.combinations(range(5), 2):
        adj = [[] for _ in range(4)]
        for k, (u, v, p, *_) in enumerate(paths):
            if k in {i, j}:
                continue
            adj[u].append((v, k))
            adj[v].append((u, k))
        seen = {0}
        order = [(0, -1, -1)]
        for v, _, _ in order:
            for w, k in adj[v]:
                if w not in seen:
                    seen.add(w)
                    order.append((w, v, k))
        if len(seen) < 4:
            continue
        for xi, xj in it.product(paths[i][2], paths[j][2]):
            loads = d[:4]
            cost = 0

            def segment(k, x):
                u, v, p, c, s = paths[k]
                return len(p) * x * x - 2 * c * x + s

            for k, x in ((i, xi), (j, xj)):
                u, v, p, *_ = paths[k]
                loads[u] += x
                loads[v] += p[-1] - x
                cost += segment(k, x)
            for w, z, k in order[:0:-1]:
                u, v, p, *_ = paths[k]
                cost += segment(k, loads[w] + p[-1] if z == u else -loads[w])
                loads[z] += loads[w] + p[-1]
            assert (cost <= base + U) == (i == 3 and j == 4 and xi == xj == D // 2)
            wins += cost <= base + U
            trials += 1
    assert wins == (allowed[-1] // 2 in allowed)
    print(
        "two-path lists",
        allowed,
        "vertices",
        len(d),
        "spoke",
        L,
        "trees",
        trials,
        "qualifying",
        wins,
    )


def runs(d, p):
    prefix = [0] + list(it.accumulate(d))
    ranges = []
    start = 0
    for i, x in enumerate(d):
        if x != p:
            ranges.append((prefix[start], i - start))
            start = i + 1
    ranges.append((prefix[start], len(d) - start))
    assert sorted(x + p * j for x, n in ranges for j in range(n + 1)) == prefix
    return ranges


def minimum(parent, loads, R, arms, step, cap):
    """Exact optimum of a fixed set of intact chains, with current limits.

    Each broken arm stores its endpoints, internal demands, line
    resistances and current limits. A separate source node is not needed
    for the residual flow because the baseline meets all balances.
    """
    best = None
    trials = 0
    for group in it.product(*(runs(d, step) for u, v, d, c, limits in arms)):
        trials += 1
        # Fixed flow when every run starts at its leftmost choice.
        base = list(loads)
        for (u, v, d, c, C), (z, n) in zip(arms, group):
            base[u] += z
            base[v] += sum(d) - z
        for i in range(len(parent) - 1, 0, -1):
            base[parent[i]] += base[i]
        origin = 0
        G = nx.MultiDiGraph()
        G.add_nodes_from(range(len(parent)))
        imbalance = [0] * len(parent)

        def expand(i, j, lo, hi, E):
            nonlocal origin
            if hi < lo:
                raise ValueError
            # Subtract a signed lower bound, making parallel arcs for
            # the increasing successive differences of convex cost.
            origin += E(lo)
            imbalance[i] += lo
            imbalance[j] -= lo
            for f in range(lo, hi):
                marginal = E(f + 1) - E(f)
                if i == j:
                    origin += min(0, marginal)
                else:
                    G.add_edge(i, j, capacity=1, weight=marginal)

        try:
            bound = sum(n for z, n in group)
            for i, u in enumerate(parent):
                if i:
                    lo = max(-bound, -(base[i] // step))
                    hi = min(bound, (cap[i] - base[i]) // step)
                    expand(u, i, lo, hi, lambda f: R[i] * (base[i] + step * f) ** 2)
            for (u, v, d, C, limits), (z, n) in zip(arms, group):
                P = [0] + list(it.accumulate(d))
                lo = max(0, max(-((c + z - x) // step) for c, x in zip(limits, P)))
                hi = min(n, min((c - z + x) // step for c, x in zip(limits, P)))
                expand(
                    u, v, lo, hi, lambda f: sum(c * (z + step * f - x) ** 2 for c, x in zip(C, P))
                )
        except ValueError:
            continue
        for v, delta in enumerate(imbalance):
            G.nodes[v]["demand"] = delta
        try:
            value = origin + nx.network_simplex(G)[0]
        except nx.NetworkXUnfeasible:
            continue
        best = value if best is None else min(best, value)
    return best, trials


def brute(parent, loads, R, arms, cap):
    # Literal expansion and traversal, including the line at the cut.
    best = None
    for cuts in it.product(*(range(len(c)) for u, v, d, c, C in arms)):
        d = list(loads)
        edges = [(v, i, R[i], cap[i]) for i, v in enumerate(parent) if i]
        for (u, v, a, r, limits), j in zip(arms, cuts):
            nodes = [u, *range(len(d), len(d) + len(a)), v]
            d.extend(a)
            edges.extend(
                (x, y, w, t)
                for tix, (x, y, w, t) in enumerate(zip(nodes, nodes[1:], r, limits))
                if tix != j
            )
        g = [[] for _ in d]
        for u, v, w, t in edges:
            g[u].append((v, w, t))
            g[v].append((u, w, t))
        order = [(0, -1, 0, 0)]
        for i, b, _, _ in order:
            order.extend((j, i, w, t) for j, w, t in g[i] if j != b)
        assert len(order) == len(d)
        cost = 0
        for i, b, w, t in order[:0:-1]:
            if d[i] > t:
                break
            cost += d[i] ** 2 * w
            d[b] += d[i]
        else:
            best = cost if best is None else min(best, cost)
    return best


def compare():
    rng = Random(27241)
    count = infeasible = trials = 0
    for _ in range(600):
        n = rng.randrange(2, 10)
        parent = [0] + [rng.randrange(j) for j in range(1, n)]
        loads = [0] + [rng.randrange(9) for _ in range(n - 1)]
        R = [0] + [rng.randrange(1, 12) for _ in range(n - 1)]
        p = rng.randrange(1, 8)
        arms = []
        for i in range(rng.randrange(1, 5)):
            size = rng.randint(2, 5)
            d = [p if rng.random() < 0.75 else rng.randrange(11) for _ in range(size)]
            arms.append(
                (
                    rng.randrange(n),
                    rng.randrange(n),
                    d,
                    [rng.randint(1, 9) for _ in range(size + 1)],
                )
            )
        for tight in (False, True):

            def limit():
                return rng.choice([rng.randrange(30), 1000]) if tight else 1000

            caps = [limit() for _ in range(n)]
            A = [(u, v, d, r, [limit() for _ in r]) for u, v, d, r in arms]
            x, t = minimum(parent, loads, R, A, p, caps)
            y = brute(parent, loads, R, A, caps)
            assert x == y, (parent, loads, R, A, p, caps, x, y)
            count += 1
            infeasible += x is None
            trials += t
    print(
        "exact capacitated comparisons", count, "infeasible", infeasible, "run combinations", trials
    )


def test():
    cases = 0
    for a in range(2, 10):
        for b in range(1, a):
            if gcd(a, b) != 1:
                continue
            for n in (2, 4, 6, 8):
                for flags in it.product([False, True], repeat=n - 1):
                    v = [0, *[z for z, on in enumerate(flags, 1) if on], n]
                    x, y = switches(v, a, b)
                    assert set(x) & set(y) == {a * b * j for j in v}
                    assert all(h - k in (a, b) for k, h in it.pairwise(y))
                    cases += 1
            for targets in [[2, 5, 7, 18], [1, 1, 9], [4, 4, 4], [0, 15, 102]]:
                gradients(a, b, targets, 9)
    print("list intersections", cases)
    # Small profiles include all cuts of any two distinct paths.
    for v in [[0, 2], [0, 1, 2]]:
        literal(2, 1, v)
    compare()


if __name__ == "__main__":
    test()
