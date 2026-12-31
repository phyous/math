"""Exact small games, ballot and graph checks. Run with python3 check.py."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations, product
from random import Random


def saddle(loss):
    """Exact simplex for max 1'x subject to (1+loss)x <= 1. Check both players."""
    n, m = len(loss), len(loss[0])
    a = [[F(1 + t) for t in row] + [F(i == j) for j in range(n)] + [F(1)]
         for i, row in enumerate(loss)]
    a += [[F(-1)] * m + [F(0)] * (n+1)]
    basis = list(range(m, m+n))
    while min(a[-1][:-1]) < 0:
        j = next(j for j, x in enumerate(a[-1][:-1]) if x < 0)
        i = min((r for r in range(n) if a[r][j] > 0),
                key=lambda r: (a[r][-1] / a[r][j], basis[r]))
        basis[i] = j
        a[i] = [x / a[i][j] for x in a[i]]
        for r in range(n+1):
            if r != i and a[r][j]:
                a[r] = [x - a[r][j] * y for x, y in zip(a[r], a[i])]
    scale = 1/a[-1][-1]
    p = [F(0)] * m
    for r, j in enumerate(basis):
        if j < m:
            p[j] = a[r][-1]*scale
    mu = [x*scale for x in a[-1][m:-1]]
    t = scale - 1
    assert min(p+mu) >= 0 and sum(p) == sum(mu) == 1
    assert max(sum(x*y for x, y in zip(row, p)) for row in loss) == t
    assert min(sum(x*y for x, y in zip(col, mu)) for col in zip(*loss)) == t
    return p, mu, t


def graph(out, w):
    """Count triangles directly. Integer weights allowed without normalization."""
    V = range(len(w))
    incoming = [{i for i in V if j in out[i]} for j in V]
    assert all(not (out[i] & incoming[i]) and i not in out[i] for i in V)
    good = set()
    for i in V:
        for j in out[i]:
            if out[j] & incoming[i]:
                good.update(((i, j), (j, i)))
    W = sum(w)
    d = min(sum(w[i] for i in incoming[j]) for j in V)
    bad = W*W - sum(w[i]*w[j] for i, j in good)
    assert bad <= 5 * W * (W-2*d)
    return d, good


def ballot(profile, alpha):
    n, m = len(profile), len(profile[0])
    V, C = range(n), range(m)
    k = int(alpha*n)+1
    q = F(n-k, n)
    rank = [list(map(r.index, C)) for r in profile]
    above = [[{x for x in C if r[x] <= r[y]} for y in C] for r in rank]
    N = [{x for x in C if x != y and
          sum(x in s[y] for s in above) >= k} for y in C]
    W = {(x, y): {v for v in V if (N[x] | {x}) <= above[v][y]}
         for x in C for y in C if x != y}
    cover = {(x, y) for (x, y), s in W.items() if len(s) >= k}
    assert all((x, b) in cover for x, y in cover for a, b in cover if y == a)
    live = sorted(set(C) - {y for x, y in cover})
    gone = set(C) - set(live)
    z = [i if i in live else next(x for x in live if (x, i) in cover) for i in C]
    T = {i: W[z[i], i] for i in gone}
    top = [min(live, key=r.__getitem__) for r in rank]
    loss = [[int(i in N[j]) for j in live] + [q*(1+(i in gone))] for i in C]
    p, mu, t = saddle(loss)
    prob = {j: p[r]+p[-1]*F(top.count(j), n) for r, j in enumerate(live)}
    assert sum(prob.values()) == 1
    out = [{j for j in C if i in N[z[j]]} for i in C]
    d, good = graph(out, mu)
    assert d >= t
    assert all(len(T[i] & T[j]) <= n-k for i, j in good if i in gone and j in gone)
    a = alpha
    K = a*a+a-1
    M = sum(mu[i] for i in gone)
    assert K*M*M <= 5*a*(1-2*t)
    e = 2*a-1
    assert (1-2*t)*(20*a*(1-a)**2+2*K*e) >= K*e*e
    # Directly test all possible choices of the k voters near a rival.
    checks = 0
    for S in combinations(V, k):
        for i in C:
            direct = set.union(*(above[v][i] for v in S))
            reach = set.union(*(above[v][j] for v in S for j in direct))
            assert set(live) <= reach
            assert F(sum(top[v] not in direct for v in V), n) <= loss[i][-1]
            assert sum(prob[j] for j in live if j not in direct) <= t
            checks += 1
    return checks, bool(gone), bool(p[-1]), t


def shifts(r):
    """Construct the lower-bound profiles and every coordinate relabeling."""
    C = list(product(range(3), repeat=r))
    voters = [sorted(C, key=lambda x: tuple((d-v) % 3 for d in x)) for v in range(3)]
    def cost(x):
        t = next((d for d in x if d), 0)
        return (3 if t else 1, 5, 5 if t == 1 else 1)
    for v in range(3):
        ds = [cost(x)[v] for x in voters[v]]
        assert ds == sorted(ds)
    # Shortest-path realization via all four-edge inequalities.
    for x, y in combinations(C, 2):
        pair = list(zip(cost(x), cost(y)))
        assert max(abs(d-e) for d, e in pair) <= min(d+e for d, e in pair)
    totals = dict.fromkeys(C, 0)
    for z in C:
        add = {x: tuple((b+c) % 3 for b, c in zip(x, z)) for x in C}
        order = [{add[x]: j for j, x in enumerate(ballot)} for ballot in voters]
        counts = [sum(R[x] < R[y] for R in order) for x, y in combinations(C, 2)]
        if z == C[0]:
            original = counts
        assert counts == original
        for x in C:
            totals[add[x]] += sorted(cost(x))[1]
    assert set(totals.values()) == {4*len(C)-3}
    if r <= 3:
        profile = [tuple(C.index(x) for x in b) for b in voters]
        assert ballot(profile, F(33, 50))[-1] == F(1, 3)


def main():
    pairs = list(combinations(range(5), 2))
    graphs = 0
    for codes in product(range(3), repeat=len(pairs)):
        out = [set() for _ in range(5)]
        for (x, y), v in zip(pairs, codes):
            if v:
                i, j = (x, y) if v == 1 else (y, x)
                out[i].add(j)
        for w in ([1]*5, [0, 1, 2, 3, 5]):
            graph(out, w)
            graphs += 1
    print('Weighted graphs checked:', graphs)
    profiles = checks = deleted = special = mixed = 0
    largest = F(0)
    def test(b, a):
        nonlocal profiles, checks, deleted, special, mixed, largest
        count, gone, used, t = ballot(b, a)
        profiles += 1
        checks += count
        deleted += gone
        special += used
        mixed += gone and used
        largest = max(largest, t)
    for m, n in ((3, 8), (4, 3)):
        for b in combinations_with_replacement(permutations(range(m)), n):
            test(b, F(33, 50))
    seed = Random(261220914)
    for _ in range(450):
        m, n = seed.randint(3, 8), seed.randint(3, 11)
        b = [seed.sample(range(m), m) for _ in range(n)]
        test(b, F(seed.randint(619, 666), 1000))
    # Stress the special action with regular majorities and extra candidates.
    base = list(product(range(3), repeat=2))
    order = [[base.index(x) for x in sorted(
        base, key=lambda x: tuple((d-v) % 3 for d in x))] for v in range(3)]
    for _ in range(90):
        b = [r[:] for r in order]
        for j in range(9, seed.randint(10, 14)):
            for voter in b:
                voter.insert(seed.randint(0, j), j)
        test(b, F(33, 50))
    assert mixed > 1
    print('Profiles:', profiles, 'rival/subset checks:', checks)
    print('With deletions:', deleted, 'special used:', special,
          'both:', mixed, 'largest t:', largest)
    for r in (2, 3, 4):
        shifts(r)
    a = F(33, 50)
    K, e = a*a+a-1, 2*a-1
    g = K*e*e / (20*a*(1-a)**2 + 2*K*e)
    assert g > F(3, 500) > F(3, 729)
    print('Shift checks at 9, 27 and 81 labels. Uniform gap at 66%:', g)


if __name__ == '__main__':
    main()
