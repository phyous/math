"""Exact cross-check of the transport, occupancy, permutation and final bills.
Uses graph elimination rather than the soft removal recursion. Standard library.
"""
from collections import defaultdict, Counter
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from functools import lru_cache
from math import factorial

SLOPE = Q(1491, 5000)
BOUND = Q(38630371, 250000)
stats = Counter()


def budget(z, u):
    return (1-z)**2 * Q((u+1)**2, 4)


def allowance(z, u, m, n):
    f = budget(z, u)
    a = Q(u*(u+1), 2) + z*(u+1)*((m+n)*u+m*n)
    return a + Q(2*m*n+n, 3)*f + Q(2*n+1, 3)*(budget(0, u)-f)


def invoice(z, m, n):
    d = 10 + (m+1)*(n+1)
    h = m+n+1
    return 1600*d**8*(m*n+2)**2*((1-z)**2*Q(2*d-3*h, 12) + (z+Q(1, 6))*h)


def opt(m, n):
    h = m+n+1
    d = 10 + (m+1)*(n+1)
    return Q(0) if 2*d <= 9*h else 1 - Q(6*h, 2*d-3*h)


def check_prices():
    a, b = 127146919, 102520757
    assert Q(1600*4*a**3, 27*300000000*b*b) <= BOUND
    assert Q(1600*4*a**3, 27*300000000*b*b) > BOUND - Q(1, 10**6)
    tests = list(range(17)) + [19, 31, 32, 64, 100, 1000, 10**9]
    for m, n in product(tests, repeat=2):
        d = 10 + (m+1)*(n+1)
        u = 5*d**3
        beta = Q(1, 2**((32*d*d-1).bit_length()))
        assert Q(1, 64*d*d) <= beta <= Q(1, 32*d*d)
        assert invoice(SLOPE, m, n) <= BOUND*d**11
        assert invoice(1, m, n) <= Q(5600, 3)*(m+n+1)*d**10
        for z in (Q(0), SLOPE, Q(1, 2), Q(1), opt(m, n)):
            a = allowance(z, u, m, n)
            assert invoice(opt(m, n), m, n) <= invoice(z, m, n)
            for k in {0, int(m*n > 0), m*n//2, m*n}:
                target = invoice(z, m, n)*beta*Q(k+11+m+n, d)
                slack = target-(1+k*k)*a-1
                assert slack >= 0 and slack**2 >= 4*k*k*a
                stats['prices'] += 1
    print("side  uniform coefficient  best invoice / d^11  factor from shape choice")
    for side in (2, 4, 16, 64, 256, 1024):
        d = 10+(side+1)**2
        val = invoice(opt(side, side), side, side) / d**11
        print(f"{side:4d} {float(BOUND):18.6f} {float(val):20.7f} {float(BOUND/val):18.3f}")


@lru_cache(None)
def resistance(demand, edges):
    """Exact Dirichlet dual norm by star-mesh elimination on all components."""
    adj = defaultdict(dict)
    for i, j, weight in edges:
        adj[i][j] = adj[j][i] = Q(weight)
    loads = defaultdict(Q, demand)
    total = Q()
    while adj:
        v = min(adj, key=lambda k: len(adj[k]))
        a = adj.pop(v)
        mass = loads.pop(v, 0)
        deg = sum(a.values())
        if deg == 0:
            assert mass == 0
            continue
        total += mass*mass/deg
        for i, w in a.items():
            loads[i] += mass*w/deg
            del adj[i][v]
        for i, j in combinations(a, 2):
            adj[i][j] = adj[j][i] = adj[i].get(j, 0) + a[i]*a[j]/deg
    assert not any(loads.values())
    return total


def row_choices(row, allowed, cols, u, full):
    if not cols:
        if row == 0 or not full:
            yield ()
        return
    j = cols[0]
    for x in range(min(allowed[j]+1, u, row)+1):
        for rest in row_choices(row-x, allowed, cols[1:], u, full):
            yield (x,)+rest


def completion(r, c, L, x, q, labels, R, C):
    """Reference branches in this test have a 2 by 2 remaining block."""
    a, b = list(r), list(c)
    for j, (i, k) in enumerate(labels):
        a[i] -= x[j]
        b[k] -= q[j]
    if min(a+b) < 0 or any(x for i, x in enumerate(a) if i not in R):
        return None
    if any(y for j, y in enumerate(b) if j not in C):
        return None
    assert sum(a) == sum(b)
    if not R or not C:
        return (0, 0) if not any(a+b) else None
    assert len(R) == len(C) == 2
    r0, r1 = [a[i]+2*L for i in R]
    c0, c1 = [b[j]+2*L for j in C]
    # Star adjustment for the first row and column preserves bottom right.
    lo, hi = max(0, r1-c0), min(r1, c1)
    assert lo <= hi
    return (lo, hi)


def price_check(r, c, U):
    m, n = len(r), len(c)
    d = 10 + (m+1)*(n+1)
    L = 3*d
    assert sum(r) == sum(c)
    R = tuple(i for i in range(m) if r[i] >= U)
    C = tuple(j for j in range(n) if c[j] >= U)
    S = [(i, j) for i in range(m) for j in range(n) if i not in R or j not in C]
    k = len(S)
    ways = [list(row_choices(r[i], c, tuple(j for ii, j in S if i == ii),
                             U, i not in R or not C)) for i in range(m)]
    scenarios = [None, *permutations(range(k), 2)]
    states = {}
    for data in product(*ways):
        x = sum(data, ())
        for st in scenarios:
            q = list(x)
            if st is not None:
                s, t = st
                q[s] += 1
                q[t] -= 1
                if q[s] > U or q[t] < 0:
                    continue
            z = completion(r, c, L, x, q, S, R, C)
            if z:
                states[x, tuple(q)] = z
    assert states
    labels = list(states)
    W = [b-a+1 for a, b in states.values()]
    ids = {lab: i for i, lab in enumerate(labels)}
    defects = []
    balanced = []
    repairs = set()
    for i, (x, q) in enumerate(labels):
        if x == q:
            balanced.append(i)
            continue
        s, = (j for j in range(k) if q[j] > x[j])
        t, = (j for j in range(k) if q[j] < x[j])
        v = (S[t][0], S[s][1])
        y = list(x)
        y[t] -= 1
        if v in S:
            y[S.index(v)] += 1
        j = ids[tuple(y), tuple(y)]
        assert W[i] <= W[j]
        if v not in S:
            stats['large receivers'] += 1
        defects.append((i, s, t, j))
        repairs.add(tuple(sorted((i, j))))
    assert len({(s, t, j) for i, s, t, j in defects}) == len(defects)
    exchanges = set()
    leaves = []
    for i, j in combinations(range(len(labels)), 2):
        x, q = labels[i]
        y, v = labels[j]
        if sum(abs(a-b) for a, b in zip(x+q, y+v)) != 2:
            continue
        exchanges.add((i, j))
        touched = {a for a in range(k) if x[a] != y[a] or q[a] != v[a]}
        assert len(touched) == 2
        D = tuple(map(max, x, y))
        Qmin = tuple(map(min, q, v))
        diff = tuple(a-b for a, b in zip(D, Qmin))
        if min(diff) < 0:
            continue
        assert sum(diff) == 1
        s = diff.index(1)
        assert 1 <= D[s] <= U
        leaves.append((i, j, s, D, touched-{s}))
    stats['states'] += len(labels)
    stats['edges'] += len(exchanges | repairs)
    for i, j in exchanges | repairs:
        a, b = states[labels[i]]
        f, g = states[labels[j]]
        count = min(b, g)-max(a, f)+1
        assert 0 < count <= min(W[i], W[j])
        assert count*d >= (k+11+m+n)*max(W[i], W[j])
        stats['actual rejections'] += int(count < max(W[i], W[j]))
    sums = defaultdict(Q)
    z = SLOPE
    for rows, cols in product(permutations(range(m)), permutations(range(n))):
        order = sorted(range(k), key=lambda i: (rows[S[i][0]], cols[S[i][1]]))
        rank = {s: a for a, s in enumerate(order)}
        stats['orders'] += 1
        for step, s in enumerate(order):
            def key(x):
                return tuple(x[t] for t in order[:step])
            same = sum(S[t][0] == S[s][0] for t in order[step+1:])
            cap = (k-step-1-same)*budget(z, U) + same*budget(0, U)
            cap += z*(U+1)*((m+n)*U + m*n)
            rates = U*(U+1)+2*cap
            children = defaultdict(lambda: defaultdict(list))
            for i in balanced:
                x = labels[i][0]
                children[key(x)][x[s]].append(i)
            moments = Counter()
            for i, j, t, a in defects:
                if s != j or rank[t] <= step:
                    continue
                x = labels[i][0]
                l = x[s]+1
                assert key(x) == key(labels[a][0])
                assert labels[a][0][s] == l - int(S[t][0] != S[s][0])
                moments[key(x), l] += x[t]*(U+1-x[t])*W[i]
            networks = defaultdict(list)
            for i, j, a, D, later in leaves:
                if s == a and all(rank[t] > step for t in later):
                    networks[key(D), D[s]].append((i, j, min(W[i], W[j])))
                    sums[i, j] += rates
            for prefix, part in children.items():
                mass = {x: sum(W[i] for i in members) for x, members in part.items()}
                assert len(part) == max(part)-min(part)+1
                for l in range(min(part)+1, max(part)+1):
                    a, b = mass[l-1], mass[l]
                    moment = moments[prefix, l]
                    assert moment <= cap*max(a, b)
                    r0 = Q(1, a)+Q(1, b)+Q(2*moment, a*b)
                    discount = Q(moments[prefix, l-1], a*a)+Q(moments[prefix, l+1], b*b)
                    demand = [(i, Q(W[i], a)) for i in part[l-1]]
                    demand += [(i, -Q(W[i], b)) for i in part[l]]
                    actual = resistance(tuple(demand), tuple(networks[prefix, l]))
                    assert 0 < actual <= r0-discount
                    stats['transport inequalities'] += 1
                    stats['positive discounts'] += int(discount > 0)
                    stats['exact saturations'] += int(actual == r0-discount)
                    stats['double discounts rejected'] += int(actual > r0-2*discount)
    for cost in sums.values():
        assert cost <= factorial(m)*factorial(n)*allowance(z, U, m, n)
    print(m, n, 'cutoff', U, 'balanced', len(balanced), 'defects', len(defects),
          'edges', len(exchanges | repairs), 'owners', len(sums))


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    check_prices()
    U = 5*26**3
    for r, c, u in [
        ((2, 2), (2, 2), 3),
        ((3, 4), (2, 2, 3), 5),
        ((2, 1, 1), (1, 1, 2), 3),
        ((2, 4, 5), (2, 4, 5), 3),
        ((2, 4, 5), (1, 1, 4, 5), 3),
        ((2, U+2, U+4), (2, U+3, U+3), U),
        ((2, 1, 1), (1, 1, 2), U),
    ]:
        price_check(r, c, u)
    print(dict(stats))
    assert min(stats[key] for key in ('actual rejections', 'double discounts rejected',
                                       'large receivers', 'positive discounts')) > 0


if __name__ == "__main__":
    main()
