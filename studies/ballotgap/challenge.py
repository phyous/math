# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0", "scipy==1.18.1"]
# ///
"""Independent exhaustive metric maximization for small voting examples."""

import numpy as np
from itertools import combinations, permutations, product
from scipy.optimize import linprog
from random import Random
from fractions import Fraction as Q


def rule(rank):
    n, m = rank.shape
    k = (33 * n) // 50 + 1
    A = (rank[:, :, None] < rank[:, None, :]).sum(axis=0) >= k
    eliminated = set()
    for x in range(m):
        bad = maxrank = rank[:, np.r_[x, np.where(A[:, x])[0]]].max(axis=1)
        for y in range(m):
            if (maxrank < rank[:, y]).sum() >= k:
                eliminated.add(y)
    C = sorted(set(range(m)) - eliminated)
    b = (n - k) / n
    special = [b * (1 + (i in eliminated)) for i in range(m)]
    V = np.column_stack([A[:, C].astype(float), special, -np.ones(m)])
    ans = linprog(
        np.r_[np.zeros(len(C) + 1), 1.0],
        A_ub=V,
        b_ub=np.zeros(m),
        A_eq=[[1.0] * (len(C) + 1) + [0.0]],
        b_eq=[1.0],
    )
    assert ans.success
    p = np.zeros(m)
    p[C] = ans.x[:-2]
    for v in range(n):
        p[C[np.argmin(rank[v, C])]] += ans.x[-2] / n
    assert abs(p.sum() - 1) < 1e-7
    return p, k, ans.fun, ans.x[-2], len(eliminated)


def metrics(rank, p, k):
    n, m = rank.shape
    # Distances d[v,c] then h[c] lower bounds on each winner percentile.
    # The constraints are exactly the bipartite quadrilateral inequalities.
    I = np.eye((n + 1) * m).reshape(n + 1, m, -1)
    A = []
    for v, w in permutations(range(n), 2):
        for c, d in permutations(range(m), 2):
            A.append(I[v, c] - I[v, d] - I[w, c] - I[w, d])
    for v in range(n):
        order = rank[v].argsort()
        for left, right in zip(order, order[1:]):
            A.append(I[v, left] - I[v, right])
    S = np.flatnonzero(p > 1e-9)
    labels = list(combinations(range(n), n - k + 1))
    solves = 0
    best = 0.0
    for high in product(labels, repeat=len(S)):
        B = A + [I[-1, c] - I[v, c] for c, group in zip(S, high) for v in group]
        b = np.r_[np.zeros(len(B)), np.ones(k)]
        for ref in range(m):
            for near in combinations(range(n), k):
                C = B + [I[v, ref] for v in near]
                s = linprog(np.r_[np.zeros(n * m), -p], A_ub=C, b_ub=b)
                assert s.success
                best = max(best, -s.fun)
                solves += 1
    return best, solves


def main():
    r = Random(31782)
    ps = list(permutations(range(3)))
    profiles = [np.array([ps[0], *tail]) for tail in product(ps, repeat=2)]
    seen = 0
    # Locate profiles where the extra column is active although an eliminated vertex exists.
    for _ in range(25000):
        m = 5
        n = 3
        rank = np.array([r.sample(range(m), m) for _ in range(n)])
        p, k, t, s, z = rule(rank)
        if z and s > 1e-8 and t > 1e-8:
            seen += 1
            profiles.append(rank)
            if seen >= 8:
                break
    print("special and eliminated profiles", seen)
    worst = 0.0
    highest = 0.0
    solves = 0
    active = 0
    for rank in profiles:
        p, k, t, s, z = rule(rank)
        worst_metric, count = metrics(rank, p, k)
        solves += count
        active += int(s > 1e-8)
        assert worst_metric <= 3 + 2 * t + 1e-7
        assert 3 + 2 * t <= 4 - 7648 / 1239925 + 1e-7
        worst = max(worst, worst_metric)
        highest = max(highest, t)
    print(
        "profiles",
        len(profiles),
        "metric LPs",
        solves,
        "largest loss",
        worst,
        "highest t",
        highest,
        "active profiles",
        active,
    )
    assert int(4 - 3 / (3**6) > 4 - 7648 / 1239925) == 1


if __name__ == "__main__":
    main()
