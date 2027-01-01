"""Checks for the deterministic online Steiner construction. No downloads."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from random import Random

checks = Counter()
U = 2**18


@lru_cache(None)
def binaries(n):
    if n == 1:
        return (None,)
    return tuple((x, y) for j in range(1, n)
                 for x in binaries(j) for y in binaries(n - j))


def test_cuts(shape, n, seed):
    """Try every shape, both cut parities, exact assignment by subset DP."""
    child, desc, dist = {}, {}, {}
    total = 0
    index = {}
    def visit(v, x):
        nonlocal total
        if v:
            w = 1 + (17 * int("1" + v, 2) + 7 * seed) % 23
            total += w
            dist[v] = dist[v[:-1]] + w
        else:
            dist[v] = 0
        if x is None:
            index[v] = len(index)
            desc[v] = [v]
            return
        child[v] = (v + "0", v + "1")
        for u, y in zip(child[v], x):
            visit(u, y)
        desc[v] = desc[v + "0"] + desc[v + "1"]
    visit("", shape)
    best = total
    for parity in range(2):
        cuts = tuple(v for v in child if v and len(v) % 2 == parity)
        @lru_cache(None)
        def assign(j, used):
            if j == len(cuts):
                return 0, ()
            v = cuts[j]
            ans = [(10**10, ())]
            for u in desc[v]:
                mask = 1 << index[u]
                if not used & mask:
                    c, keys = assign(j + 1, used | mask)
                    ans.append((c + dist[u] - dist[v], (u,) + keys))
            return min(ans)
        c, keys = assign(0, 0)
        assert len(keys) == len(set(keys)) == len(cuts)
        best = min(c, best)
        rep = dict(zip(cuts, keys))
        pieces = []
        for v in ("",) + cuts:
            stack = list(child[v])
            labels = []
            while stack:
                u = stack.pop()
                if u in rep:
                    labels.append(index[rep[u]])
                elif u in index:
                    labels.append(index[u])
                else:
                    stack.extend(child[u])
            assert len(labels) == len(set(labels)) <= 4
            pieces.append(labels)
        assert max(Counter(i for p in pieces for i in p).values()) <= 2
        assert len(set(partition(n, pieces))) == 1
        checks["cut systems"] += 1
    assert best * 2 <= total


def partition(n, sets):
    roots = list(range(n))
    for group in sets:
        if len(group) < 2:
            continue
        old = {roots[k] for k in group}
        rep = min(old)
        roots = [rep if k in old else k for k in roots]
    return tuple(roots)


def edge(x, y):
    return (x, y) if x < y else (y, x)


def mst(d, edges, free=()):
    n = len(d)
    label = list(partition(n, free))
    result = set()
    for i, j in sorted(set(edges), key=lambda e: (d[e[0]][e[1]], e)):
        a, b = label[i], label[j]
        if a != b:
            label = [a if k == b else k for k in label]
            result.add((i, j))
    return result


def run(d, order, budget):
    """Exact integer replay. None means full slots with idle tails skipped."""
    n = len(d)
    price = lambda tree: sum(d[x][y] for x, y in tree)
    @lru_cache(None)
    def component(p):
        candidates = []
        other = [v for v in range(n) if v not in p]
        for size in range(min(len(other), len(p) - 2) + 1):
            for extra in combinations(other, size):
                nodes = sorted(p + extra)
                tree = mst(d, combinations(nodes, 2))
                candidates.append((price(tree), len(tree), tuple(sorted(tree))))
        cost, _, tree = min(candidates)
        return cost, tree
    choices = set()
    oldout = set()
    base = set()
    active = set()
    series = []
    dmin = min(d[i][j] for i in range(n) for j in range(i))
    dmax = max(map(max, d))
    tiers = [i for i in range(dmin.bit_length() - 1, dmax.bit_length() + 10)
             if dmin <= 2**i <= dmax * 512]
    for v in order:
        if active:
            p = min(active, key=lambda w: (d[v][w], w))
            base.add(edge(p, v))
        active.add(v)
        if len(active) == 1:
            continue
        edits = 1
        loops = 0
        while budget is None or loops < budget:
            options = []
            for e in base:
                left = partition(n, base - {e})
                D = d[e[0]][e[1]]
                for x, y in combinations(sorted(active), 2):
                    if left[x] != left[y] and d[x][y] * 100001 < D * 100000:
                        options.append((D, -d[x][y], e, (x, y)))
            if not options:
                break
            D, _, drop, add = max(options)
            prev = base.copy()
            base.remove(drop)
            base.add(add)
            for t in {1} | {d[x][y] + 1 for x, y in prev | base}:
                if not (d[add[0]][add[1]] < t <= D):
                    part = lambda E: partition(n, [e for e in E if d[e[0]][e[1]] < t])
                    assert part(prev) == part(base)
            edits += 2
            checks["base exchanges"] += 1
            loops += 1
        if budget is None:
            assert loops <= 10**6
        b = price(base)
        candidates = [p for k in (2, 3, 4)
                      for p in combinations(sorted(active), k)]

        @lru_cache(None)
        def gain(i, data):
            start, top = 2**(i - 9), 2**i
            ends = {start, top}
            for e in base:
                t = d[e[0]][e[1]]
                if start < t < top:
                    ends.add(t)
            same, earlier = [], []
            for j, comp in data:
                if j == i:
                    same.append(comp)
                elif j % 9 < i % 9 and abs(i-j) < 9:
                    earlier.append((j, comp))
                    for t in (2**(j-9), 2**j):
                        if start < t < top:
                            ends.add(t)
            ans = 0
            cuts = sorted(ends)
            for u, t in zip(cuts, cuts[1:]):
                links = [e for e in base if d[e[0]][e[1]] < t]
                links += [p for j, p in earlier if 2**(j-9) < t <= 2**j]
                rank = len(set(partition(n, links))) - len(set(partition(n, links + same)))
                ans += (t-u) * rank
            return ans
        for color in range(9):
            own = [i for i in tiers if i % 9 == color and
                   (any(j == i for j, _ in choices) or
                    (3*2**i >= dmin and 2**(i-9) < max(d[x][y] for x, y in base)))]
            loops = 0
            while budget is None or loops < budget:
                move = []
                for i in own:
                    s = 2**i
                    g = gain(i, frozenset(choices))
                    for p in candidates:
                        action = (i, p)
                        sign = -1 if action in choices else 1
                        cost = component(p)[0]
                        if sign > 0 and cost >= (len(p)-1)*s:
                            continue
                        g2 = gain(i, frozenset(choices ^ {action}))
                        delta = g2 - g - sign * (cost + s//32)
                        checks["toggle comparisons"] += 1
                        if delta * 128 >= s:
                            score = s//512 if delta * 64 >= s else s//1024
                            move.append((score, delta, action))
                if not move:
                    break
                _, _, (i, p) = max(move)
                if (i, p) in choices:
                    checks["removals"] += 1
                choices ^= {(i, p)}
                edits += len(component(p)[1])
                loops += 1
                checks["component moves"] += 1
            if budget is None:
                assert loops < 10**22

        free = [p for i, p in choices]
        gsum = sum(gain(i, frozenset(choices)) for i in {i for i, _ in choices})
        # Different route to the accessible rank saving, using a contracted MST.
        saving = b - price(mst(d, base, free))
        assert gsum <= saving
        aux = base.copy()
        cost = 0
        for p in free:
            cost += component(p)[0]
            aux.update(component(p)[1])
        out = mst(d, aux)
        W = price(out)
        assert W <= b - saving + cost
        assert len(oldout ^ out) <= 2*edits
        oldout = out
        M = component(tuple(sorted(active)))[0]
        if budget is None:
            assert W*5000 <= 9999*M
            assert gsum - cost >= sum(3*2**i//128 for i, _ in choices)
            assert 229*b <= 256*(F(3, 2)*M + 27*sum(2**i for i, _ in choices))
        checks["prefixes"] += 1
        series.append((len(active), F(M, U), F(b, U), F(W, U), len(choices)))
        gain.cache_clear()
    return series


def metric(n, rng):
    d = [[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(i):
            x = rng.choice([1, 3, 7, 13, 27, 53, 101, 120, 128, 252, 255, 259, 1000])
            if j == 0:
                x = rng.choice([4, 17, 58, 124, 128, 130, 190])
            d[i][j] = d[j][i] = x * U
    for k in range(n):
        for i in range(n):
            for j in range(n):
                d[i][j] = min(d[i][j], d[i][k]+d[k][j])
    return d


if __name__ == "__main__":
    for n in range(2, 10):
        for seed, shape in enumerate(binaries(n)):
            test_cuts(shape, n, seed)
    rng = Random(98762274)
    for trial in range(72):
        d = metric(8, rng)
        order = rng.sample(range(8), 7)
        run(d, order, None)
        run(d, order, 1)
    d = [[U*((x != 0)+(y != 0)) if x != y else 0 for x in range(10)] for y in range(10)]
    hub = run(d, range(1, 10), None)
    print("hub, n / optimum / base / output / selected")
    for row in hub:
        print(*row)
    err = 9*2048*2560*300000
    assert err*10**8 < 10**22
    A = F(200002, 100000)
    out = A-(F(229, 256)*A-F(3, 2)-F(15, 10**8))/1152+F(3, 10**8)
    assert out < F(199977, 100000)
    print("final bound", out)
    print(dict(checks))
