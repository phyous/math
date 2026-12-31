"""Alternative finite topology audit. Generate walls already extended to earlier
walls, delete atomic edges, and follow reachability in the planar dual. No
geometric re-extension is used. Intersections keyed by the two line labels."""

from math import atan2
from random import Random
from collections import defaultdict, Counter
from itertools import combinations

R = Random(29033148)


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def p(w, t):
    return tuple(x + (y - x) * t for x, y in zip(*w))


def meet(w, u):
    a, b = w
    c, d = u
    dx, dy = sub(b, a), sub(d, c)
    den = cross(dx, dy)
    if abs(den) < 1e-20:
        return float("inf"), float("inf")
    t = sub(c, a)
    return cross(t, dy) / den, cross(t, dx) / den


def pair(i, j):
    return tuple(sorted((i, j)))


def generate(n):
    a, b, c = (0.0, 0.0), (2.0, 0.0), (0.74, 1.9)
    walls = [(a, b), (b, c), (c, a)]
    X = set()
    tips = {}
    nodes = {pair(0, 1): b, pair(1, 2): c, pair(2, 0): a}
    for i in range(3, n + 3):
        for _ in range(5000):
            h, k = R.sample(range(i), 2)
            cand = (p(walls[h], R.uniform(0.03, 0.97)), p(walls[k], R.uniform(0.03, 0.97)))
            touched = []
            for j, w in enumerate(walls):
                if j in (h, k):
                    continue
                t, u = meet(cand, w)
                if 0 < t < 1 and 0 < u < 1:
                    touched.append((j, t))
            if i > 3 and not touched:
                continue
            if i == 4 and len(touched) != 1:
                continue
            if any(pair(j, jj) in X for (j, _), (jj, _) in combinations(touched, 2)):
                continue
            break
        else:
            raise ValueError()
        walls.append(cand)
        for j, t in touched:
            X.add((j, i))
            nodes[j, i] = p(cand, t)
        for j, z in zip((h, k), cand):
            tips[j, i] = (i, j)
            nodes[j, i] = z
    return walls, nodes, X, tips


def audit(n):
    walls, pt, X, T = generate(n)
    order = {}
    owner = {}
    ray = {}
    adj = defaultdict(list)
    positions = {}
    for i, w in enumerate(walls):
        u, v = w
        d = sub(v, u)

        def key(pair):
            return sum(a * b for a, b in zip(d, pt[pair]))

        L = order[i] = sorted((z for z in pt if i in z), key=key)
        for j, z in enumerate(L):
            positions[i, z] = j
        for a, b in zip(L, L[1:]):
            owner[a, b] = owner[b, a] = i
            ray[a, b] = 1
            ray[b, a] = -1
            adj[a].append(b)
            adj[b].append(a)
    for a in adj:
        adj[a].sort(key=lambda b: atan2(*sub(pt[b], pt[a])[::-1]))
    face = {}
    cycles = []
    for a, b in owner:
        if (a, b) in face:
            continue
        q = []
        while (a, b) not in face:
            q.append((a, b))
            face[a, b] = len(cycles)
            a, b = b, adj[b][adj[b].index(a) - 1]
        cycles.append(q)
    assert len(cycles) == n + len(X) + 2
    corners = {}
    for f, q in enumerate(cycles):
        labs = {owner[e] for e in q}
        if min(labs) < 3 or len(labs) != 3:
            continue
        tokens = set()
        for e1, e2 in zip(q[-1:] + q[:-1], q):
            a, v = e1
            v1, b = e2
            assert v == v1
            if v not in T or owner[e1] == owner[e2]:
                continue
            stem, sup = T[v]
            side = b if sup == owner[e2] else a
            tokens.add((v, ray[v, side]))
        assert tokens
        corners[f] = tokens
    used = set()
    remote = defaultdict(set)
    count = Counter(internal=len(corners))
    for s in range(3, n + 3):
        d = sub(walls[s][1], walls[s][0])
        for eps in [-1, 1]:
            erased = set()
            directions = {}
            base = {face[e] for e in owner if owner[e] == s and ray[e] == eps}
            for x in order[s]:
                if x not in X:
                    continue
                t = sum(x) - s
                sense = eps if cross(d, sub(walls[t][1], walls[t][0])) > 0 else -eps
                a = x
                j = positions[t, x]
                while 0 <= j + sense < len(order[t]):
                    j += sense
                    b = order[t][j]
                    erased.add(pair(a, b))
                    a = b
                    if b in X:
                        break
                    if b in T and T[b][1] == t:
                        directions[b] = -sense
            # Connected components after simultaneous removal in the dual.
            P = list(range(len(cycles)))

            def root(k):
                while k != P[k]:
                    k = P[k]
                return k

            sides = set()
            for a, b in erased:
                i, j = face[a, b], face[b, a]
                P[root(i)] = root(j)
                sides.update((i, j))
            opened = {root(i) for i in base}
            extra = sides - base
            count["remote"] += len(extra)
            assert all(root(i) in opened for i in extra)
            for f in extra:
                remote[f].add((s, eps))
            for v, r in directions.items():
                stem, sup = T[v]
                if any(owner[v, b] == stem and pair(v, b) not in erased for b in adj[v]):
                    assert (v, r) not in used
                    used.add((v, r))
            count["bases"] += 1
    claimed = set()
    for f, tokens in corners.items():
        free = tokens - used
        if free:
            assert not free & claimed
            claimed |= free
        else:
            assert remote[f]
            count["remote_only"] += 1
    count["directions_used"] = len(used)
    return count


if __name__ == "__main__":
    total = Counter()
    for _ in range(1800):
        total.update(audit(R.randint(6, 22)))
    print(total)
    assert total["remote_only"] > 0
