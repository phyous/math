# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0"]
# ///
"""Exhaust entire labelled graphs, including topology choices, to check
compression, all losses, the approximation, and the integral flow exception.
Edge orientations at a cut follow the paper.
"""

import itertools as it, random
from radial_round import quadratic, evalq, thin

rng = random.Random(529369)


def direct(n, edges, R, dem, r):
    graph = [[] for _ in range(n)]
    for l, (u, v) in enumerate(edges):
        graph[u].append((v, l))
        graph[v].append((u, l))
    out = {}
    for cut in it.combinations(range(len(edges)), r):
        seen = {0}
        order = [(0, 0, 0)]
        for u, p, l in order:
            for v, t in graph[u]:
                if t not in cut and v not in seen:
                    seen.add(v)
                    order.append((v, u, t))
        if len(order) < n:
            continue
        b = dem.copy()
        score = 0
        for v, p, t in order[:0:-1]:
            b[p] += b[v]
            score += R[t] * b[v] ** 2
        out[cut] = score
    return out


def compress(n, E, R, b):
    graph = [{} for _ in range(n)]
    for l, (u, v) in enumerate(E):
        graph[u][v] = l
        graph[v][u] = l
    leaves = [v for v in range(1, n) if len(graph[v]) == 1]
    C = 0
    for v in leaves:
        ((w, t),) = graph[v].items()
        C += R[t] * b[v] ** 2
        b[w] += b[v]
        del graph[w][v]
        graph[v].clear()
        if w and len(graph[w]) == 1:
            leaves.append(w)
    marks = {0} | {v for v in range(n) if len(graph[v]) >= 3}
    bank = []
    used = set()
    for u in sorted(marks):
        for v, t in graph[u].items():
            if t in used:
                continue
            prev = u
            I = []
            P = [t]
            while v not in marks:
                I.append(v)
                w, j = next((w, k) for w, k in graph[v].items() if w != prev)
                prev, v = v, w
                P.append(j)
            used.update(P)
            bank.append((u, v, I, P))
    return C, marks, bank


def no_negative_cycle(n, E, R, q, limits):
    # Baseline current q[i] oriented according to E. A shortest negative
    # cycle in the residual graph is an improving integer perturbation.
    z = [0] * n
    for _ in range(n):
        update = False
        for i, ((u, v), f, r) in enumerate(zip(E, q, R)):
            a, b = limits[i]
            if f < b and z[v] > z[u] + (2 * f + 1) * r:
                z[v] = z[u] + (2 * f + 1) * r
                update = True
            if f > a and z[u] > z[v] + (1 - 2 * f) * r:
                z[u] = z[v] + (1 - 2 * f) * r
                update = True
        if not update:
            return True
    return False


def verify(n, E, unit):
    m = len(E)
    r = m - n + 1
    R = [1] * m if unit else [rng.randint(1, 20) for _ in E]
    dem = [0] + [1 if unit else rng.randint(0, 7) for _ in range(1, n)]
    raw = direct(n, E, R, dem, r)
    if not raw:
        return (0,) * 7
    b = dem.copy()
    C, marks, bank = compress(n, E, R, b)
    assert len(marks) <= 2 * r and len(bank) == r + len(marks) - 1
    rebuilt = {}
    app = 10**30
    ok = 0
    formed = 0
    loops = 0
    proposals = 0
    for cut in it.combinations(range(len(bank)), r):
        graph = [[] for _ in E]
        for ii, (u, v, I, P) in enumerate(bank):
            if ii in cut:
                continue
            path = [u] + I + [v]
            for a, j, t in zip(path, path[1:], P):
                graph[a].append((j, t))
                graph[j].append((a, t))
        nodes = [0]
        idx = {0: 0}
        parent = [0]
        res = [0]
        for v in nodes:
            for w, t in graph[v]:
                if w not in idx:
                    idx[w] = len(nodes)
                    nodes.append(w)
                    parent.append(idx[v])
                    res.append(R[t])
        if not marks.issubset(idx):
            continue
        formed += 1
        opts = []
        for i in cut:
            u, v, I, P = bank[i]
            loops += u == v
            opts.append((idx[u], idx[v], [b[w] for w in I], [R[e] for e in P]))
        model = quadratic(parent, [b[i] for i in nodes], res, opts, C)
        approx = thin(model, 1, 5)
        val = min(evalq(model, x) for x in approx)
        app = min(app, val)
        proposals += len(approx)
        opt = 10**30
        location = None
        for ids in it.product(*(range(len(e[3])) for e in opts)):
            fullkey = tuple(sorted(bank[i][3][j] for i, j in zip(cut, ids)))
            xs = tuple(sum(d[:j]) for (u, v, d, Rs), j in zip(opts, ids))
            score = evalq(model, xs)
            assert score == raw[fullkey] and fullkey not in rebuilt
            rebuilt[fullkey] = score
            if score < opt:
                opt = score
                location = xs
        assert opt <= val and 5 * val <= 6 * opt
        if all(all(w == 1 for w in d) for u, v, d, c in opts):
            # Collapse each arm to a supply D at the right end plus a
            # controllable flow x forwarded out of the left end to it.
            size = len(parent)
            supply = [b[v] for v in nodes]
            arcs = [(a, j) for j, a in enumerate(parent) if j]
            U = sum(dem)
            bounds = [(0, U) for j in arcs]
            flow = []
            cost = res[1:]
            offset = C
            # An arm is a bounded convex arc with slope shifted by h.
            # Encode its residual marginal test on two extra signed arcs
            # by expanding the original chain with unit internal loads.
            for (u, v, d, c), x in zip(opts, location):
                supply[u] += x
                supply[v] += sum(d) - x
                path = [u] + list(range(size, size + len(d))) + [v]
                size += len(d)
                for j, (a, y, z) in enumerate(zip(path, path[1:], c)):
                    arcs.append((a, y))
                    flow.append(x - j)
                    cost.append(z)
                    bounds.append((-j, len(d) - j))
            for j in range(len(parent) - 1, 0, -1):
                supply[parent[j]] += supply[j]
            flow = supply[1:] + flow
            assert opt == offset + sum(Ri * fi**2 for Ri, fi in zip(cost, flow))
            assert no_negative_cycle(size, arcs, cost, flow, bounds)
            ok += 1
    assert rebuilt == raw
    assert 5 * app <= 6 * min(raw.values())
    return (1, formed, loops, len(rebuilt), ok, proposals, app == min(raw.values()))


for unit in [True, False]:
    total = [0] * 7
    for n in (3, 4, 5):
        for size in range(n, n * (n - 1) // 2 + 1):
            for E in it.combinations(it.combinations(range(n), 2), size):
                total = [a + b for a, b in zip(total, verify(n, E, unit))]
    print(
        "unit",
        unit,
        "graphs, topologies, loops, trees, integral flow checks, candidates, exact agreements",
        total,
        flush=True,
    )
