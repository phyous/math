"""Test the weighted short-span construction against direct induced copies."""
from fractions import Fraction
from itertools import combinations, product
from random import Random
from math import inf

rng = Random(703)


def violates(a, b):
    found = False
    for x, y in zip(a, b):
        if x < y and found:
            return True
        if x > y:
            found = True
    return False


def covering(a, conflicts):
    return all(a[i]+a[j] >= j-i for i, j in conflicts)


def roundup(a):
    # All open intervals in the parity-dependent rounding, quarter-unit inputs.
    for k in (1, 3, 5, 7):
        x = Fraction(k, 8)
        yield tuple(int(r) + int(r-int(r) >= (1-x if (i+int(r)) % 2 else x))
                    for i, r in enumerate(a))


def repair(g, a):
    n = len(g)
    time = [[inf]*n for _ in range(n)]
    for x, y in combinations(range(n), 2):
        for i in range(n):
            if g[i][x] > g[i][y]:
                time[x][y] = min(time[x][y], i+a[i])
    transitive = 0
    for i in range(n):
        for x in range(i):
            for y in range(i+1, n):
                w = max(time[x][i], time[i][y])
                transitive += int(w < time[x][y])
                time[x][y] = min(time[x][y], w)
    cost = 0
    result = []
    for i in range(n):
        def before(x, y):
            return time[x][y] < i if x < y else time[y][x] >= i

        ranks = [sum(before(y, x) for y in range(n) if x != y) for x in range(n)]
        assert sorted(ranks) == list(range(n)), "activation order is cyclic"
        bad = [time[x][y] for x, y in combinations(range(n), 2)
               if (g[i][x] - g[i][y])*(ranks[x]-ranks[y]) > 0]
        assert all(i-a[i] <= t <= i+a[i] for t in bad), "activation missed its interval"
        if not a[i]:
            result.append(g[i])
            continue
        candidates = [tuple(int(r < k) for r in ranks) for k in range(n+1)]
        err, row = min((sum(x != y for x, y in zip(g[i], z)), z) for z in candidates)
        assert err*err <= 2*len(bad), "threshold inversion bound"
        result.append(row)
        cost += err
    assert not any(violates(u, v) for u, v in combinations(result, 2)), "span repair contains an identity"
    assert cost*cost <= 9*n*n*sum(a), "weighted span inequality"
    return cost, transitive


def check():
    parity = 0
    for a in product((Fraction(i, 4) for i in range(9)), repeat=4):
        candidates = list(roundup(a))
        constraints = [(i, j) for i, j in combinations(range(4), 2)
                       if a[i]+a[j] >= j-i]
        assert all(covering(b, constraints) for b in candidates), "rounded radius lost cover"
        assert sum(map(sum, candidates)) == 4*sum(a), "rounded radius mean"
        parity += 1
    hosts = closure = positive = 0
    for n in (3, 5, 9, 17):
        if n == 3:
            inputs = product(product((0, 1), repeat=n), repeat=n)
        else:
            inputs = [tuple(tuple(rng.randrange(2) for j in range(n))
                            for i in range(n)) for _ in range(100)]
        for g in inputs:
            pairs = [(i, j) for i, j in combinations(range(n), 2) if violates(g[i], g[j])]
            if n == 3:
                options = [a for a in product(range(n), repeat=n) if covering(a, pairs)]
            else:
                a = [0]*n
                rng.shuffle(pairs)
                for i, j in pairs:
                    d = max(0, j-i-a[i]-a[j])
                    u = rng.randrange(d+1)
                    a[i] += u
                    a[j] += d-u
                options = [a]
            for a in options:
                cost, inc = repair(g, a)
                closure += inc
                positive += int(cost > 0)
                hosts += 1
            h = max([j-i for i, j in pairs] + [0])
            cost, _ = repair(g, [h/2]*n)
            assert cost*cost <= n*n*(n-1)*(h+1), "uniform span guarantee"
    assert positive and closure
    print("integer radius repairs", hosts, "nonzero edits", positive,
          "strict path advances", closure, "fractional profiles", parity)


if __name__ == '__main__':
    check()
