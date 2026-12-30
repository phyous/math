"""Diameter-four certificates for projective polarity interconnects.

Only Python's standard library. The two probability computations use exact
fractions. Sampling at the end is an illustration apart from the proofs.
"""

import random
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import comb, exp, log


def counts(q):
    """Keys: adjacent, shared neighbor, smaller and larger exclusive sizes."""
    Q, R = q + 1, q * q
    cross = Q * q
    rr = (Q * q + R * (q + 1)) // 2 - cross
    rows = {
        (1, 0, q - 1, q): cross,
        (1, 1, q - 1, q - 1): rr,
        (0, 1, q - 1, q - 1): comb(Q, 2),
        (0, 1, q - 1, q): Q * R - cross,
        (0, 1, q, q): comb(R, 2) - rr,
    }
    assert sum(rows.values()) == comb(q * q + q + 1, 2)
    return rows


@cache
def bound(d, D, skip, r):
    """Conditional first/last hop counts integrated in a single sum."""
    s = 1 - r * r
    total = 0
    for x in range(d + 1):
        w = comb(d, x) * r**x * (1 - r) ** (d - x)
        l = (1 - r + r * s ** (x - 2)) ** x if skip else 1
        t = (1 - r + r * s**x) ** (D - x if skip else D)
        total += w * l * t
    return total


def hypergeom(d, D, skip, r):
    """Different calculation. Separate both subset sizes and matching hits."""
    s = 1 - r * r
    val = F(0)
    # Group by the integer exponent before adding exact fractions.
    coeff = Counter()
    for x in range(d + 1):
        for y in range(D + 1):
            for z in range(max(0, x + y - D), min(x, y) + 1):
                mult = comb(d, x) * comb(x, z) * comb(D - x, y - z)
                coeff[x + y, x * y - (2 * z if skip else 0)] += mult
    coeff2 = Counter()
    for (j, k), m in coeff.items():
        coeff2[k] += m * r**j * (1 - r) ** (d + D - j)
    for k, w in coeff2.items():
        val += w * s**k
    return val


def outage(key, r):
    edge, common, d, D = key
    return (1 - r) ** edge * (1 - r * r) ** common * bound(d, D, not edge, r)


def graph(q):
    """Direct construction for prime q only."""
    assert all(q % i for i in range(2, q))
    pts = [(1, i, j) for i in range(q) for j in range(q)]
    pts += [(0, 1, i) for i in range(q)] + [(0, 0, 1)]
    adj = [set() for _ in pts]
    for j, (x, y, z) in enumerate(pts):
        for i in range(j):
            a, b, c = pts[i]
            if (a * x + b * y + c * z) % q == 0:
                adj[i].add(j)
                adj[j].add(i)
    assert sorted(map(len, adj)) == [q] * (q + 1) + [q + 1] * (q * q)
    return adj


def classify(G, i, j):
    e = int(j in G[i])
    c = len(G[i] & G[j])
    assert c == 1 or (e and c == 0)
    return e, c, *sorted((len(G[i]) - e - c, len(G[j]) - e - c))


def audit(G, i, j):
    """Test both matching properties and disjointness of internal link sets."""
    A, B = G[i] - G[j] - {j}, G[j] - G[i] - {i}
    missing = [[], []]
    used = set()
    for a in A:
        for b in B:
            if b in G[a]:
                assert j not in G[i]
                path = [a, b]
            else:
                (mid,) = G[a] & G[b]
                assert mid not in (i, j)
                if mid in A or mid in B:
                    missing[int(mid in B)].append((a, b))
                    continue
                path = [a, mid, b]
            for k in range(1, len(path)):
                e = tuple(sorted(path[k - 1 : k + 1]))
                assert e not in used
                used.add(e)
    for pairs in missing:
        assert len({a for a, b in pairs}) == len({b for a, b in pairs}) == len(pairs)
        if i in G[j]:
            assert not pairs


def small():
    G = graph(2)
    edges = [(i, j) for i, L in enumerate(G) for j in L if i < j]
    pairs = [(i, j) for i, j in combinations(range(len(G)), 2)]
    misses = Counter()
    for mask in range(1 << len(edges)):
        H = [set() for _ in G]
        for k, (i, j) in enumerate(edges):
            if (mask >> k) & 1:
                H[i].add(j)
                H[j].add(i)
        for i, j in pairs:
            S = {i}
            for _ in range(4):
                S |= set().union(*(H[u] for u in S))
            if j not in S:
                misses[i, j] += 1
    for i, j in pairs:
        key = classify(G, i, j)
        miss = F(misses[i, j], 1 << len(edges))
        limit = outage(key, F(1, 2))
        assert miss <= limit and (not key[0] or miss == limit)
    print("Exhaustive subgraphs of order 7:", 1 << len(edges))


def simulate(G, r, trials, seed):
    """Direct Boolean adjacency expansion. Stop at four, count failed trials."""
    rng = random.Random(seed)
    N = len(G)
    edges = [(i, j) for i, L in enumerate(G) for j in sorted(L) if i < j]
    V = [1 << i for i in range(N)]
    failures = 0
    for _ in range(trials):
        adj = [[] for _ in G]
        masks = V.copy()
        for i, j in edges:
            if rng.randrange(r.denominator) < r.numerator:
                adj[i].append(j)
                adj[j].append(i)
                masks[i] |= V[j]
                masks[j] |= V[i]
        for _ in range(3):
            nxt = masks.copy()
            for i, L in enumerate(adj):
                x = masks[i]
                for j in L:
                    x |= masks[j]
                nxt[i] = x
            masks = nxt
        failures += min(masks) != (1 << N) - 1
    return failures


def main():
    small()
    checked = 0
    for q in [2, 3, 5, 7, 11, 31]:
        G = graph(q)
        hist = Counter()
        for i, j in combinations(range(len(G)), 2):
            key = classify(G, i, j)
            hist[key] += 1
            if q < 31 or (i * len(G) + j) % 313 == 0:
                audit(G, i, j)
                checked += 1
        assert hist == counts(q)
    print("Path audits:", checked, "ER31 pair types:", sorted(hist.items()))
    for r in [F(9, 20), F(12, 25), F(1, 2)]:
        total = F(0)
        for key, n in counts(31).items():
            e, _, d, D = key
            assert bound(d, D, not e, r) == hypergeom(d, D, not e, r)
            total += n * outage(key, r)
        print("Retention", r, "global failure upper bound", float(total))
        target = {F(9, 20): F(67, 1000), F(12, 25): F(5, 1000), F(1, 2): F(9, 10000)}
        assert total < target[r]
    # An intentionally difficult finite-size control for the limit formula.
    for retention in [F(7, 20), F(9, 20)]:
        m = 150
        fails = simulate(G, retention, m, 9841)
        c = 31**2 * float(retention) ** 4 - 4 * log(31)
        print(
            "Retention",
            retention,
            "simulation successes",
            m - fails,
            "of",
            m,
            "limit evaluated as if finite",
            round(exp(-exp(-c) / 2), 6),
        )


if __name__ == "__main__":
    main()
