"""Finite tests of path assembly, star obstructions, levels and entropy bounds.
Standard library only. The theorem has an asymptotic quantifier.
"""
from collections import Counter, deque
from fractions import Fraction as F
from itertools import combinations
from math import comb


def log_bounds(x):
    # log(x) = 2 atanh(z), with a geometric bound on the tail.
    z = (x-1)/(x+1)
    assert isinstance(z, F) and 0 < z < 1
    a = sum(2*z**i/i for i in range(1, 100, 2))
    return a, a + 2*z**101/(101*(1-z*z))


def H_lower(x):
    return sum(u*log_bounds(1/u)[0] for u in (x, 1-x))/log_bounds(F(2))[1]


def margins():
    limit = F(1831, 1000)
    g1 = limit - (F(11, 3) - 2*H_lower(F(1, 3)))
    g2 = 2*H_lower(F(181, 1000)*limit)/limit - F(10009, 10000)
    g3 = (2/(F(363, 1000)*limit)-1)**2/4 - F(1002, 1000)
    assert min(g1, g2, g3) > 0
    # 2^(1/10000) <= 1.0001 <= 2^(2/10000).
    assert 2 < F(10001, 10000)**10000 < 4
    assert F(3, 10000) + F(363, 1000)*F(2, 10000) < F(4, 10000)
    print("Entropy and growth slack at least", *(float(g) for g in (g1, g2, g3)))


def sets(bits, k):
    return [sum(part) for part in combinations(bits, k)]


def graph(k, s):
    universe = [1 << i for i in range(2*k+s)]
    return {x: sets((u for u in universe if not u & x), k)
            for x in sets(universe, k)}


def layers(G, r, k, s):
    depths = {r: 0}
    q = deque([r])
    while q:
        v = q.popleft()
        for w in G[v]:
            if w not in depths:
                depths[w] = depths[v]+1
                q.append(w)
    assert len(depths) == len(G)
    layer = {}
    for v in G:
        j = (v & ~r).bit_count()
        layer[v] = min(2*j, 2*(k-j)+1)
    assert max(depths.values()) == 2+(k-2)//s
    assert s != 1 or layer == depths
    for i, count in Counter(layer.values()).items():
        u, odd = divmod(i, 2)
        assert count == comb(k, u)*comb(k+s, u+(s if odd else 0))
    for v, i in layer.items():
        if i == 0:
            continue
        u, odd = divmod(i, 2)
        inward = comb(u+s, s) if odd else u*comb(k+s-u, s-1)
        assert sum(layer[w] == i-1 for w in G[v]) == inward
    return depths


def obstruction(G, r, x, sparse, t):
    d = len(G[x])
    n = len(G)
    # Check a local potential against every edge, with no limit on visits.
    slots = {v: (4 if sparse else 2, 1) for v in G}
    slots[x] = (1, 0)
    if sparse:
        for v in G[x]:
            slots[v] = (2, 0)
    for v in G[r]:
        slots[v] = (4 if sparse else 2, 0)
    slots[r] = (8 if sparse else 4, 0)


    for v, (w, z) in slots.items():
        assert (2-z)*w >= max(slots[y][0] for y in G[v])
    stock = {v: a[1] for v, a in slots.items()}
    stock[x] = 2*t+(2 if sparse else 1)*d
    assert sum(stock.values()) == n+2*t-2
    assert stock[x] < t*slots[r][0]


def path(G, gate, ports, interior, blocked):
    # Work backward, stopping immediately at a spare first neighbor.
    parent = {gate: None}
    q = deque([gate])
    while q:
        v = q.popleft()
        for w in G[v]:
            if w in blocked or w in parent:
                continue
            if w in ports:
                out = [w, v]
                while parent[v] is not None:
                    v = parent[v]
                    out.append(v)
                return out
            if w in interior:
                parent[w] = v
                q.append(w)


def tight(G, r, x, requests):
    # With both stars empty, pay for two disjoint transmissions per
    # request, even when their shared last neighbor already has stock.
    d, t = len(G[x]), len(requests)
    target = Counter(requests)
    gates, ports = set(G[r]), set(G[x])
    assert not (ports & gates) and not (ports | gates) & set(target)
    board = {v: int(v not in gates | ports and v not in target) for v in G}
    board[x] = 2*(t+d)
    assert sum(board.values()) == len(G)+2*t-len(target)-1
    interior = {v for v in G if board[v] == 1}
    moves = []

    def send(u, v):
        assert u in board and v in G[u] and u & v == 0
        assert board[u] >= 2
        board[u] -= 2
        board[v] += 1
        moves.append((u, v))


    for z in requests:
        for gate in G[z]:
            if gate not in interior and gate not in gates:
                continue
            route = path(G, gate, ports, interior, set())
            if route is None:
                continue
            other = path(G, gate, ports, interior, set(route[:-1]))
            if other is None:
                continue
            for walk in (route, other):
                ports.remove(walk[0])
                send(x, walk[0])
                send(x, walk[0])
                for u, v in zip(walk, walk[1:]):
                    send(u, v)
                interior.difference_update(walk)
            gates.discard(gate)
            send(gate, z)
            break
        else:
            raise AssertionError(("path assembly failed", len(G), t, len(target)))
    assert all(board[v] >= t_v for v, t_v in target.items())
    assert board[x] == 2*(d-3*t)
    return len(moves)


def experiment(k, s):
    G = graph(k, s)
    r = next(iter(G))
    dist = layers(G, r, k, s)
    x = max(dist, key=dist.get)
    sparse = s <= k-2
    d = len(G[r])
    t = d//(3 if sparse else 2)
    obstruction(G, r, x, sparse, t+1)
    if not sparse:
        common = set(G[x]).intersection(G[r])
        assert common and 2*t+d >= 4*t
        return len(G)*d, 0, 0
    candidates = [v for v in G if v != x and v != r and dist[v] >= 2
                  and v not in G[x]]
    candidates.sort(key=lambda v: (v*137+11) % 65537)
    moves = 0
    widths = sorted(set([1, (t+1)//2, t]))
    for a in widths:
        requests = [r]*(t+1-a)+candidates[:a-1]
        moves += tight(G, r, x, requests)
    if (k, s) == (6, 3):
        for z in [24, 26, 28, 29, 30, 32]:
            if 3*z <= d:
                count = tight(G, r, x, [r]*z)
                assert count > 0
            else:
                obstruction(G, r, x, True, z)
            print("t, available, needed", z, d+z, 4*z)
    print("k, s, d, t, supports, moves", k, s, d, t, widths, moves)
    return len(G)*d, len(widths), moves


if __name__ == "__main__":
    margins()
    sizes = [(k, 1) for k in range(2, 9)] + [(k, 2) for k in range(3, 7)]
    sizes += [(4, 3), (5, 3), (6, 3), (5, 4), (4, 5)]
    totals = [sum(row) for row in zip(*(experiment(k, s) for k, s in sizes))]
    print(len(sizes), "graphs in the threshold suite, edge checks, plays, moves", totals)
