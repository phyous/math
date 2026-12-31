"""All paths in all closures of recursive trees up to seven vertices."""

from itertools import product

trees = npaths = reverse = sharp = 0
for n in range(2, 8):
    for parent in product(*(range(i) for i in range(1, n))):
        trees += 1
        ancestor = [(0,)]
        for j, p in enumerate(parent, 1):
            ancestor.append((*ancestor[p], j))
        d = max(map(len, ancestor))
        nb = [set() for _ in range(n)]
        for i, path in enumerate(ancestor):
            for j in path[:-1]:
                nb[i].add(j)
                nb[j].add(i)
        for path in ancestor[1:]:
            for v in path:
                stack = [(v, {v})]
                while stack:
                    u, seen = stack.pop()
                    for w in nb[u] - seen:
                        if w not in path:
                            stack.append((w, seen | {w}))
                            continue
                        if w == 0:
                            continue
                        budget = 1 << (d - len(ancestor[w]))
                        assert len(seen) <= budget, (parent, path, v, w, seen)
                        npaths += 1
                        if w < v and len(seen) > 1:
                            reverse += 1
                        if len(seen) == budget and budget > 1:
                            sharp += 1
print("trees / links / upward with interior / equality length>1:", trees, npaths, reverse, sharp)
# Sharp jointly for all d, even if d must be minimal.
for d in range(2, 15):
    levels = {i: tuple(range(i + 1)) for i in range(d)}

    def build(prefix, h):
        if h == 0:
            return []
        root = len(levels)
        levels[root] = prefix + (root,)
        return build(levels[root], h - 1) + [root] + build(levels[root], h - 1)

    path = [0]
    for j in range(1, d):
        interior = build(levels[j], d - j - 1)
        assert len(interior) + 1 == 2 ** (d - j - 1)
        path += interior + [j]
    assert len(path) == len(levels) == 2 ** (d - 1)
    assert len(set(path)) == len(path)
    assert max(map(len, levels.values())) == d
    assert all(u in levels[v] or v in levels[u] for u, v in zip(path, path[1:]))
print("All sums sharp, exact depth, d=2...14")
