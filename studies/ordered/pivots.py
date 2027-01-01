"""Exact finite challenges to the projection repair. Python 3.10+, standard library."""
from collections import deque
from itertools import combinations, permutations
from functools import lru_cache
from math import sqrt


def bit(x, i):
    return (x >> i) & 1


@lru_cache(None)
def constraints(p):
    return tuple((i, j) for i, j in combinations(range(len(p)), 2) if p.index(i) < p.index(j))


def sort(p, y):
    return tuple(sorted(p, key=lambda i: -bit(y, i)))


@lru_cache(None)
def cuts(p):
    return tuple(sum(1 << i for i in p[:j]) for j in range(len(p) + 1))


def best(x, allowed):
    d = min((x ^ y).bit_count() for y in allowed)
    return d, tuple(y for y in allowed if (x ^ y).bit_count() == d)


@lru_cache(None)
def allprojections(p):
    allowed = tuple(x for x in range(1 << len(p))
                    if all(bit(x, i) >= bit(x, j) for i, j in constraints(p)))
    return [best(x, allowed) for x in range(1 << len(p))]


@lru_cache(None)
def copies(n, x, y):
    return sum(bit(x, i) == bit(y, j) == 1 and bit(x, j) == bit(y, i) == 0
               for i, j in combinations(range(n), 2))


def fresh(p, x, a):
    return sum(bit(x, i) == bit(a, i) == 0 and bit(x, j) == bit(a, j) == 1
               for i, j in combinations(p, 2))


def audit_orders(n):
    # Test (12) and (13) even at tied nearest projections.
    total, nonzero, strict, worst = 0, 0, 0, (0, 1)
    for p in permutations(range(n)):
        old = allprojections(p)
        for x, (d, minima) in enumerate(old):
            extra = best(x, cuts(p))[0] - d
            for a in minima:
                nxt = sort(p, a)
                f = fresh(p, x, a)
                assert extra**2 <= 2*f, "extra threshold charge"
                oldpairs, newpairs = set(constraints(p)), set(constraints(nxt))
                assert oldpairs <= newpairs and f <= len(newpairs - oldpairs), "fresh pair ledger"
                new = allprojections(nxt)
                for y, (dy, _) in enumerate(old):
                    q = copies(n, x, y)
                    gain = new[y][0] - dy
                    total += 1
                    nonzero += gain > 0
                    strict += gain > 0 and gain < dy
                    assert 0 <= gain and gain*gain <= 8*q, "projected future increase"
                    if q and gain*gain*worst[1] > q*worst[0]:
                        worst = gain*gain, q
    assert nonzero and strict
    print("orders", n, "cases", total, "positive increases", nonzero, "worst ratio", *worst)


def distances(n):
    # No projections here. Build every forbidden mask by its four cell addresses.
    patterns = []
    for i, j in combinations(range(n), 2):
        for k, l in combinations(range(n), 2):
            positive = (1 << (i*n + k)) | (1 << (j*n + l))
            negative = (1 << (i*n + l)) | (1 << (j*n + k))
            patterns.append((positive | negative, positive))
    size = 1 << (n*n)
    q = [sum(x & m == u for m, u in patterns) for x in range(size)]
    todo = deque(x for x in range(size) if not q[x])
    d = [0 if not a else n*n for a in q]
    while todo:
        x = todo.popleft()
        for i in range(n*n):
            y = x ^ (1 << i)
            if d[y] > d[x] + 1:
                d[y] = d[x] + 1
                todo.append(y)
    return q, d


def repair(x, q):
    n = len(x)
    p = tuple(reversed(range(n)))
    out = []
    theta = min(1.0, (n/max(q, 1))**(1/3))
    alpha = 1/sqrt(n*theta)
    charged, used, nt = 0., 0, 0
    for t, row in enumerate(x):
        d, solutions = allprojections(p)[row]
        y = solutions[-1]
        e, thresholds = best(row, cuts(p))
        f = fresh(p, row, y)
        b = 2*sqrt(2*(n-t-1)*sum(copies(n, row, s) for s in x[t+1:]))
        if q > n and e-d < b-alpha*f:
            y = thresholds[0]
            charged += e-d
            nt += 1
        else:
            charged += b-alpha*f
            used += f
        out.append(y)
        p = sort(p, y)
    paid = sum((a^z).bit_count() for a, z in zip(x, out))
    assert used <= n*(n-1)//2 and paid <= charged + alpha*used + 1e-9, "telescoping ledger"
    assert not any(copies(n, a, z) for a, z in combinations(out, 2)), "committed identity"
    return paid, nt


def audit_hosts(n):
    counts, optimum = distances(n)
    excess, maxcost, nthreshold = 0, 0, 0
    for m, (q, d) in enumerate(zip(counts, optimum)):
        x = tuple(m >> (i*n) & ((1 << n)-1) for i in range(n))
        assert sum(copies(n, a, z) for a, z in combinations(x, 2)) == q
        cost, nt = repair(x, q)
        assert d <= cost, "below true edit distance"
        assert cost**6 <= 3**6 * n**8 * q, "identity exponent six"
        excess += cost > d
        maxcost = max(maxcost, cost)
        nthreshold += nt
    assert excess and nthreshold
    print("hosts", len(optimum), "free", counts.count(0), "max optimum", max(optimum),
          "max cost", maxcost, "strictly suboptimal", excess, "threshold steps", nthreshold)


if __name__ == "__main__":
    audit_orders(6)
    audit_hosts(4)
