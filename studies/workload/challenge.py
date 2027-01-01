"""Adversarial finite checks independent of the scheduling submission."""

from fractions import Fraction as Q
from itertools import product
from math import ceil, prod


def cells():
    # Work in twelfths of an operation. Sweep the full offset circle.
    # A cut packet may jump by a large gap on the line. An anchored one
    # has a non-lattice gap within the nominal progression.
    attempts = overloads = biased = 0
    for p, tau, gap in product(range(1, 13), (13, 14, 16, 17), (0, 1, 5, 9, 12, 51)):
        x = [p * k + (gap if k >= 21 else 0) for k in range(46)]
        avg = [Q(0)] * len(x)
        naive = [Q(0)] * len(x)
        for y in range(tau):
            groups = {}
            for k, c in enumerate(x):
                t = (c - y) // tau
                groups.setdefault(t, []).append(k)
            for t, ks in groups.items():
                a = y + t * tau
                b = a + tau
                weight = Q(0)
                for k in ks:
                    reps = ceil(Q(b - x[k], p)) - ceil(Q(a - x[k], p))
                    assert reps >= len(ks)
                    weight += Q(1, reps)
                    avg[k] += Q(1, reps)
                    naive[k] += Q(1, len(ks))
                assert weight <= 1
                attempts += 1
                overloads += int(len(ks) * p > tau)
        assert avg == [p] * len(x)
        biased += sum(int(a > p) for a in naive)
    assert overloads > 0 and biased > 0
    print(
        "cell checks",
        attempts,
        "raw weight overloads",
        overloads,
        "endpoint biases",
        biased,
    )


def matching():
    # Abstract hypergraph with size-2 and size-3 edges. Check the full
    # conditional deletion law after all selections, including collisions.
    edges = [
        {0, 1, 2},
        {0, 3, 4},
        {5, 1, 6},
        {5, 3, 2},
        {7, 8, 2},
        {7, 9, 4},
        {10, 6},
        {10, 11},
    ]
    vertices = sorted(set.union(*edges))
    d = [Q(n, 32) for n in (5, 6, 7, 8, 9, 10, 11, 12)]
    lam = Q(1, 4)
    q = [lam * a for a in d]
    incident = {v: [i for i, e in enumerate(edges) if v in e] for v in vertices}
    coin = {v: (1 - lam) / prod(1 - q[i] for i in incident[v]) for v in vertices}
    assert all(1 - lam <= x <= 1 for x in coin.values())
    wd = [a * (1 - lam) ** (1 - len(e)) for a, e in zip(d, edges)]
    used = {v: Q(0) for v in vertices}
    nextd = used.copy()
    prob = 0
    count = collision = 0
    for bits in product((False, True), repeat=len(edges)):
        idx = [i for i, x in enumerate(bits) if x]
        p = prod(a if b else 1 - a for b, a in zip(bits, q))
        prob += p
        killed = set().union(*(edges[i] for i in idx))
        for v in vertices:
            if v in killed:
                continue
            used[v] += p * coin[v]
            nextd[v] += p * sum(
                wd[i] * prod(coin[u] for u in edges[i])
                for i in incident[v]
                if not (edges[i] & killed)
            )
        # Test one polyhedral extremal weight vector at a time.
        for test in ({0, 5, 7, 10}, {1, 3, 8, 9}, {2, 4, 6, 11}):
            weight = {i: len(edges[i] & test) for i in idx}
            assert all(a <= 1 for a in weight.values())
            lost = sum(
                weight[i]
                for i in idx
                if any(i != j and edges[i] & edges[j] for j in idx)
            )
            if not lost:
                continue
            colors = list(product((False, True), repeat=len(idx)))
            good = 0
            for red in colors:
                blue = set().union(*(edges[j] for u, j in enumerate(idx) if not red[u]))
                counted = sum(
                    weight[i] for u, i in enumerate(idx) if red[u] and edges[i] & blue
                )
                assert counted <= lost
                good += int(8 * counted >= lost)
            assert 7 * good >= len(colors)
            count += len(colors)
            collision += 1
    assert prob == 1
    for v in vertices:
        assert used[v] == 1 - lam
        alt = 0
        for i in incident[v]:
            extra = prod(
                (1 - q[j]) ** (1 - len(edges[i] & e))
                for j, e in enumerate(edges)
                if e & edges[i]
            )
            alt += d[i] * extra
        assert nextd[v] / used[v] == alt
    print(
        "selection/split tests",
        count,
        "positive loss cases",
        collision,
        "degree identities",
        len(vertices),
    )


def pair_weights():
    # Only an accounting example, no global schedule asserted.
    # Equal-time empty slots require distinct reserve colors. Concentrating
    # the missing positions defeats the first two loss tests in isolation.
    N = 512
    xi = Q(1, 64)
    packets = N // 4
    unmatched = list(range(packets))
    assert 1 <= xi * N and max(unmatched.count(j) for j in range(N)) <= xi * N
    # Every packet has the same N regular jobs as the monitored packet.
    assert sum(Q(N, N) for _ in unmatched) > xi * N
    # Only N/16 of their cells are marked reserve at the common position.
    assert packets > N // 16
    print(
        "coincident holes",
        packets,
        "available reserve labels",
        N // 16,
        "paired limit",
        xi * N,
    )


cells()
matching()
pair_weights()
