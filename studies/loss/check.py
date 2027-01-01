"""Finite tests of allocation, posterior and revenue calculations. No downloads."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import lcm, prod


def demand_law(m):
    """m i.i.d. integer ER goods capped at m, prices measured in units of 1/m."""
    D = lcm(*range(1, m + 1))
    counts = [D // j - (D // (j + 1) if j < m else 0) for j in range(1, m + 1)]
    assert sum(counts) == D
    assert all(j * sum(counts[j - 1:]) == D for j in range(1, m + 1))
    # Count totals exactly with no simulation or tail truncation.
    mass = [1]
    for _ in range(m):
        out = [0] * (len(mass) + m)
        for j, c in enumerate(counts, start=1):
            for i, a in enumerate(mass):
                out[i + j] += c * a
        mass = out
    denominator = D ** m
    assert sum(mass) == denominator
    best, price, tail = 0, None, 0
    for j in reversed(range(len(mass))):
        tail += mass[j]
        if j * tail > best:
            best, price = j * tail, j
    bundle = Q(best, m * denominator)
    H = sum(Q(1, j) for j in range(1, m + 1))
    largest = sum(Q(denominator - (D - D // j) ** m, denominator) for j in range(1, m + 1))
    cap = H - (largest - 1) / m
    # Compute the cap again by conditioning on the *exact* maximum.
    # Here total - max + 1 is the integer payoff for the cap of one.
    cdf = 0
    removed = 0
    for j, weight in enumerate(counts, start=1):
        previous = cdf
        cdf += weight
        removed += (j-1) * (cdf**m - previous**m)
    total = sum(i*f for i,f in enumerate(mass))
    assert cap == Q(total - removed, m*denominator), "cap versus exact maximum"
    assert bundle <= cap <= H
    if m == 64:
        assert price == 224 and Q(29431,10000) < bundle < Q(29433,10000), "finite bundle price"
    print(f"m={m:2d}  best price {price}/{m}  BREV {float(bundle):.8f}"
          f"  optimized caps {float(cap):.8f}  harmonic {float(H):.8f}")


def law(masses):
    return {x: Q(a, sum(masses.values())) for x, a in masses.items()}


def monopoly(f):
    return max(x * sum(p for t, p in f.items() if t >= x) for x in f)


def menu_value(v, offers):
    # Probabilities and prices are in sixths, ties favor seller.
    return max((sum(x * y for x, y in zip(a, v)) - p, p, a) for a, p in offers)


def coupling():
    # Integer cutoffs here are for the finite identities alone.
    # The asymptotic small-mass assumption is not imposed.
    b, d, budget = 2, 3, 9
    laws = [law(f) for f in (
        {1: 4, 2: 2, 4: 3, 6: 1},
        {1: 1, 2: 5, 3: 2, 5: 4},
        {1: 2, 2: 1, 4: 2, 7: 3},
        {1: 4, 2: 3, 5: 1, 9: 5},
        {1: 8, 3: 1, 8: 1},
    )]
    n = len(laws)
    bad = n - 1
    r = [monopoly(f) for f in laws]
    low = [sum(t * z for t, z in f.items() if t <= b) for f in laws]
    points = list(product(*laws))
    P = {v: prod(f[x] for f, x in zip(laws, v)) for v in points}

    def event(y):
        return sum(t for t in y[:bad] if t > d) <= budget

    Qmass = sum(z for y, z in P.items() if event(y) and y[bad] <= d)
    assert 0 < Qmass < 1

    @lru_cache(None)
    def step(prefix):
        i = len(prefix)
        f = laws[i]
        if i == bad:
            c = sum(z for t, z in f.items() if t <= d)
            return ({t: Q(int(t <= d)) for t in f},
                    {t: Q(int(t <= d)) / c for t in f}, 1 - c)
        # Independently enumerate all original continuations.
        def h(x):
            return sum((prod(g[t] for g, t in zip(laws[i+1:bad], rest))
                        for rest in product(*laws[i+1:bad])
                        if event(prefix + (x,) + rest)), Q())
        assert h(0) > 0
        retain = {t: h(t) / h(0) for t in f}
        w = {t: Q(t) / low[i] if t <= b else Q() for t in f}
        q = sum(f[t] * (1 - a) for t, a in retain.items())
        assert q <= r[i] / d
        assert sum(f[t] * w[t] for t in f) == 1
        assert all(a == 1 or w[t] == 0 for t, a in retain.items())
        return retain, w, q

    joint = defaultdict(dict)

    def walk(x, prefix, weight):
        i = len(prefix)
        if i == n:
            assert x not in joint[prefix] and event(prefix)
            joint[prefix][x] = weight
            return
        keep, w, q = step(prefix)
        a = keep[x[i]]
        if a:
            walk(x, prefix + (x[i],), weight * a)
        if a < 1:
            for t, wt in w.items():
                if wt:
                    walk(x, prefix + (t,), weight * (1-a) * laws[i][t] * wt)

    for x in points:
        walk(x, (), P[x])
    assert sum(sum(t.values()) for t in joint.values()) == 1
    menus = [
        [((0,)*n, 0), ((6,)*n, 90), ((4,)*n, 50), ((1,6,5,0,6), 47),
         ((6,0,6,6,0), 73), ((6,6,2,3,5), 62), ((0,4,1,6,3), 20)],
        [((0,)*n, 0), ((6,)*n, 87), ((6,6,6,6,0), 76), ((1,3,5,3,1), 28)]
        + [(tuple(6 * int(j == i) for j in range(n)), 29) for i in range(n)],
    ]
    choices = [{x: menu_value(x, m) for x in points} for m in menus]
    pairs = groups = mixed = negative = positive = 0
    max_density = 0
    tightest = Q()
    for y, row in joint.items():
        output = sum(row.values())
        ref = P[y] / Qmass
        ratio = Q(1)
        posterior = []
        qs = []
        for i, yi in enumerate(y):
            f = laws[i]
            keep, w, q = step(y[:i])
            qs.append(q)
            if i == bad:
                pi = q
            else:
                ratio *= (1-q) * (1+q*w[yi])
                pi = q*w[yi] / (1+q*w[yi])
            post = {yi: 1-pi}
            if pi:
                for t, a in keep.items():
                    if a < 1:
                        post[t] = f[t] * (1-a) * pi / q
            assert sum(post.values()) == 1
            posterior.append(post)
        assert output == ref * ratio
        max_density = max(max_density, ratio)
        groups_y = defaultdict(list)
        for x, weight in row.items():
            J = tuple(i for i in range(n) if x[i] != y[i])
            assert all(y[i] <= d < x[i] for i in J)
            assert prod(law_i[xi] for law_i, xi in zip(posterior, x)) * output == weight
            groups_y[J].append((x, weight))
            pairs += 1
        for J, states in groups_y.items():
            groups += 1
            mixed += int(len(states) >= 2)
            for choice in choices:
                uy, py, ay = choice[y]
                residual = bound = Q()
                for x, weight in states:
                    ux, px, ax = choice[x]
                    U = ux - sum((x[j] - y[j]) * ay[j] for j in J)
                    assert U >= uy >= 0
                    value = sum(x[j] * (ax[j] - ay[j]) for j in J) - U
                    assert px <= 6 * sum(y) + value
                    residual += weight * max(0, value)
                    positive += int(value > 0)
                    negative += int(any(ax[i] < ay[i] for i in J))
                    for i in J:
                        top = max((x[j] for j in J if j != i), default=0)
                        harmonic = sum((Q(1,k) for k in range(d+1, top+1)), Q())
                        bound += weight * (6 - ay[i]) * r[i] / qs[i] * (2 + harmonic)
                assert residual <= bound, "coupling payment bound"
                if bound > 0:
                    tightest = max(tightest, residual/bound)
    assert tightest == Q(13,27), "measured slack of finite coupling"
    print("maximum residual over its bound", float(tightest))
    assert mixed > 0 and negative > 0 and positive > 0 and max_density > 1
    print("outputs, pairs, groups, nonsingleton groups, negative slopes, positive charges:",
          len(joint), pairs, groups, mixed, negative, positive)


if __name__ == '__main__':
    coupling()
    for size in (2,4,8,16,32,64):
        demand_law(size)
