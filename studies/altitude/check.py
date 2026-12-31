"""Exact finite cross-checks for chronological walks and hitting probabilities."""
from collections import Counter
from itertools import permutations, product
from random import Random

stats = Counter()


def cube(d):
    return [(i, i ^ (1 << j)) for i in range(1 << d) for j in range(d)
            if i & (1 << j) == 0]


def four_order():
    # Theorem 15 of Kulamarva, with index 1 in the low bit.
    keys = [(3, 0), (1, 1), (2, 1), (4, 0), (1, 0), (3, 1), (2, 0), (4, 1)]
    def rank(e):
        i, j = e
        direction = (i ^ j).bit_length()
        mask = 10 if direction in (1, 3) else 5
        return keys.index((direction, (i & mask).bit_count() % 2))
    return sorted(cube(4), key=rank)


def erase(path):
    # Remove loops as soon as a vertex reappears.
    simple = []
    for u in path:
        if u in simple:
            idx = simple.index(u)
            assert len(simple) - idx >= 4
            del simple[idx+1:]
        else:
            simple.append(u)
    return simple


def brute(n, edges, den):
    """Enumerate all move/wait paths, ignoring coins when standing elsewhere."""
    m = len(edges)
    mass = moves = marks = score = 0
    longest = 0
    position = {frozenset(e): i for i, e in enumerate(edges)}
    def search(t, path, prob):
        nonlocal mass, moves, marks, score, longest
        u = path[-1]
        while t < m and u not in edges[t]:
            t += 1
        if t < m:
            a,b = edges[t]
            v = a if u == b else b
            assert prob % den == 0
            search(t+1, path, (prob//den)*(den-1))
            search(t+1, path+[v], prob//den)
            return
        stats['walk outcomes'] += 1
        cnt = 0
        for i, (a,b) in enumerate(zip(path, path[1:])):
            seen = set(path[:i+1])
            later = set(path[i+1:])
            cnt += len((seen & later) - {a,b})
        length = len(path)-1
        simple = erase(path)
        value = len(simple)-1
        indices = [position[frozenset((a,b))] for a,b in zip(simple, simple[1:])]
        assert all(a < b for a,b in zip(indices, indices[1:]))
        assert value >= length-2*cnt
        if value < length:
            stats['outcomes with erasure'] += 1
        if value == length:
            longest = max(longest, value)
        mass += prob
        moves += length*prob
        marks += cnt*prob
        score += value*prob
    for u in range(n):
        search(0, [u], den**m)
    assert mass == n*den**m
    assert moves*den == 2*m*den**m
    assert score >= moves-2*marks
    return moves, marks, longest


def visit_pass(edges, level, root, C, scale, den):
    # Exact integer numerators over scale, all updated values remain integral.
    n = len(level)
    peak = [0]*n
    F = [0]*n
    F[root] = scale
    E = W1 = W2 = D = 0
    saved = []
    down = Counter()
    for s,t in edges:
        u,v = sorted((s,t),key=level.__getitem__)
        r = level[v]
        assert level[u]+1 == r
        down[v] += 1
        assert down[v] <= C*r
        a,b = F[u], F[v]
        saved.append((F[s], F[t]))
        diff = a-b
        assert diff % den == 0
        step = diff//den
        F[v] += step
        if u != root:
            E += r*r*diff*diff
            F[u] -= step
            peak[u] = max(peak[u], F[u])
            stats['interior updates'] += 1
        else:
            D += 1
        peak[v] = max(peak[v], F[v])
    for v in range(n):
        if level[v] == 1:
            W1 += peak[v]**2
        if level[v] >= 2:
            W2 += level[v]*peak[v]**2
    assert 100*C*C*W2 <= D*scale**2
    assert 17*C*E <= 10*D*scale**2
    return saved


def test(n, edges, levels=None, C=1):
    assert len(set(map(frozenset, edges))) == len(edges)
    den = 16*C
    scale = den**len(edges)
    moves, marks, longest = brute(n, edges, den)
    cross = 0
    for x in range(n):
        lev = levels[x] if levels is not None else [(x^i).bit_count() for i in range(n)]
        left = visit_pass(edges, lev, x, C, scale, den)
        right = visit_pass(reversed(edges), lev, x, C, scale, den)[::-1]
        a = b = D = 0
        for e,(s,t),(u,v) in zip(edges,left,right):
            if x in e:
                D += 1
                continue
            if lev[e[0]] < lev[e[1]]:
                a += s*v
                b += t*u
            else:
                a += t*u
                b += s*v
        assert 20*C*max(a,b) <= D*scale**2
        cross += a+b
    # The forward/backward product has twice the denominator's exponent.
    assert marks*scale*den == cross
    assert 20*C*(moves - 2*marks) >= 2*len(edges)*scale
    stats['orders'] += 1
    return longest


def guarantee(n, edges, start, fixed):
    # Numerators of the conditional expected score over den^(2m+1).
    # Recompute from a fixed start and deterministic initial decisions.
    den = 16
    scale = den**len(edges)
    coins = fixed+[1]*(len(edges)-len(fixed))
    moves = marks = 0
    def tick(A,u,v,h):
        transfer,rem = divmod(h*(A[u]-A[v]),den)
        assert not rem
        A[u] -= transfer
        A[v] += transfer
    for x in range(n):
        later = []
        G = [0]*n
        G[x] = scale
        for (u,v),h in zip(reversed(edges),reversed(coins)):
            later.append((G[u],G[v]))
            tick(G,u,v,h)
            G[x] = scale
        mass = [0]*n
        mass[start] = scale
        joint = [0]*n
        joint[x] = mass[x]
        for (u,v),h,(g,l) in zip(edges,coins,reversed(later)):
            if x == 0:
                moves += h*(mass[u]+mass[v])*scale
            if x not in (u,v):
                marks += h*(joint[u]*l+joint[v]*g)
            tick(joint,u,v,h)
            tick(mass,u,v,h)
            joint[x] = mass[x]
    return moves - 2*marks


def construct(n, edges):
    start = max(range(n), key=lambda x: guarantee(n,edges,x,[]))
    fixed = []
    path = [start]
    for u,v in edges:
        if path[-1] not in (u,v):
            fixed.append(0)
            continue
        prev = guarantee(n,edges,start,fixed)
        left = guarantee(n,edges,start,fixed+[0])
        right = guarantee(n,edges,start,fixed+[16])
        assert 16*prev == 15*left + right
        fixed.append(16 if right > left else 0)
        if fixed[-1]:
            path.append(v if u == path[-1] else u)
    found = erase(path)
    assert 20*n*(len(found)-1) >= 2*len(edges)
    print('constructed path',found)


def main():
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    for order in permutations(cube(2)):
        assert test(4, list(order)) >= 2
    assert test(16, four_order()) == 3
    construct(16, four_order())
    construct(32, cube(5))
    rng = Random(43876)
    for d, trials in [(3, 30), (4, 15), (5, 6), (6, 2)]:
        for rep in range(trials):
            order = cube(d)
            rng.shuffle(order)
            if rep % 3 == 1:
                order = [e for e in order if rng.random() < .65]
            test(1 << d, order)
    # Noncube case for the general statement. K_(2,4) has at most four
    # neighbors one level closer to any root, so C=2 suffices.
    sides = ([0,1], [2,3,4,5])
    complete = list(product(*sides))
    levels = [[0 if i == j else 2 if (i < 2) == (j < 2) else 1
               for j in range(6)] for i in range(6)]
    for _ in range(15):
        rng.shuffle(complete)
        test(6, complete, levels, 2)
    assert stats['outcomes with erasure'] > 0
    for key, count in stats.items():
        print(key,count)


if __name__ == '__main__':
    main()
