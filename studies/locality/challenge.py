"""Independent path minimax and pair-cover search for four-site goals."""

import itertools as it
from functools import lru_cache


def graph(q, kind):
    h = [(i, i + 1) for i in range(q)]
    if "odd" in kind:
        h[-1] = (q - 1, 0)
        h.append((0, q))
        if "two" in kind:
            h.append((0, q + 1))
        if "tail" in kind:
            h.append((q, q + 1))
    else:
        h += [(0, q + 1), (0, q + 2), (q, q + 3), (q, q + 4)]
    return h


def game(edges, cap=8):
    n = len(edges)
    k = [set(e) for e in edges]
    win = [
        sum(1 << i for i in a)
        for a in it.combinations(range(n), 3)
        if len(set.union(*(k[i] for i in a))) == 4
        and not set.intersection(*(k[i] for i in a))
    ]

    @lru_cache(None)
    def M(s, r):
        if not s or all(i.bit_count() > r for i in s):
            return False
        c = 0
        for a in s:
            if a.bit_count() <= 1:
                return True
            c |= a
        while c:
            m = c & -c
            c -= m
            t = {i & ~m for i in s if (i & ~m).bit_count() < r}
            if B(tuple(sorted(t)), r - 1):
                return True
        return False

    @lru_cache(None)
    def B(s, r):
        if not s:
            return False
        b = 0
        for a in s:
            b |= a
            if a.bit_count() == 1:
                b = a
                break
        while b:
            m = b & -b
            b -= m
            if not M(tuple(i for i in s if not i & m), r):
                return False
        return True

    for i in range(3, min((n + 1) // 2 + 1, cap + 1)):
        ok = []
        for j in range(n):
            t = {a & ~(1 << j) for a in win if (a & ~(1 << j)).bit_count() < i}
            if B(tuple(sorted(t)), i - 1):
                ok.append(j)
        if ok:
            return i, ok
    return None


def criterion(E):
    def local(V):
        n = len(V)
        if n < 5:
            return None
        W = {v: {u for x in E if v in x for u in x if u != v} for v in V}
        m = sum(map(len, W.values())) // 2
        if any(W[u] & W[v] for u in V for v in W[u]):
            if n == 5 and sorted(map(len, W.values())) == [1, 1, 2, 3, 3]:
                return None
            return 3
        hi = {v for v in V if len(W[v]) >= 3}
        all = hi
        for q in range(1, 2 * n):
            all = set().union(*(W[u] for u in all))
            if q % 2 and all & hi:
                if n == 6 and m == 6 and q == 5:
                    return None
                return (q + 4).bit_length()
        return None

    times = []
    left = {u for x in E for u in x}
    while left:
        comp = {left.pop()}
        while True:
            bigger = comp | {u for x, y in E for u, v in [(x, y), (y, x)] if v in comp}
            if bigger == comp:
                break
            comp = bigger
        left -= comp
        t = local(comp)
        if t:
            times.append(t)
    return min(times) if times else None


def test():
    n = 6
    edges = list(it.combinations(range(n), 2))
    counts = {}
    for k in range(1 << len(edges)):
        E = [a for i, a in enumerate(edges) if (k >> i) & 1]
        t = criterion(E)
        ans = game(E, 4)
        if (ans[0] if ans else None) != t:
            raise ValueError((E, t, ans))
        counts[t] = counts.get(t, 0) + 1
    assert counts == {3: 26989, None: 5779}
    print("six vertices through four turns", counts)


test()
for q in (5, 7, 9, 11, 13):
    for kind in ("line", "odd", "oddtwo", "oddtail"):
        g = graph(q, kind)
        actual = game(g, 5)
        assert (actual[0] if actual else None) == criterion(g)
    print("Odd length checked", q)


def seed(h):
    goals = []
    T = set()
    X = set()
    for c in range(2):
        vertices = ["o"] + [f"v{c}-{i}" for i in range(2 * h - 1)] + ["o"]
        for i in range(2 * h):
            edge = frozenset((vertices[i], vertices[i + 1], f"p{c}-{i}"))
            if i < h:
                tag = f"t{i}"
                T.add(tag)
                goals.append(edge | {tag})
            else:
                tag = f"x{c}-{i}"
                X.add(tag)
                goals.extend([edge | {tag}, edge | {f"y{c}-{i}"}])
    return goals, T, X


def pairable(goals, exclude, owned):
    from itertools import combinations

    residuals = [g - owned for g in goals if exclude not in g]
    if min(map(len, residuals)) < 2:
        return False
    # Remove supersets first. Every remaining search instance in this
    # family admits even a distinct-representatives solution against the
    # middle triples, but we permit arbitrary disjoint pairs here.
    antichain = frozenset(
        frozenset(g) for g in residuals if not any(f < g for f in residuals)
    )

    @lru_cache(None)
    def cover(gs):
        if not gs:
            return True
        g = min(gs, key=lambda z: (len(z), sorted(z)))
        for a, b in combinations(sorted(g), 2):
            s = frozenset((a, b))
            rem = frozenset(t - s for t in gs if not s <= t)
            if all(len(t) >= 2 for t in rem) and cover(rem):
                return True
        return False

    return cover(antichain)


for h in (2, 3, 4, 5, 6, 8, 10, 12):
    goals, T, X = seed(h)
    V = frozenset().union(*goals)
    assert (
        len(V) == 13 * h - 1 and len(goals) == 6 * h and all(len(e) == 4 for e in goals)
    )
    checks = 0
    for x in sorted(X):
        assert pairable(goals, x, (T | X) - {x})
        checks += 1
    for t in sorted(T):
        for u in sorted(V - (T | X)):
            assert pairable(goals, t, ((T | X) - {t}) | {u})
            checks += 1
    print("Kernel size and deletion tests", h, checks, flush=True)
