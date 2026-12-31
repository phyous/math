# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0", "scipy==1.18.1"]
# ///
import itertools, numpy as np, sys, runpy
from scipy.optimize import linprog
from math import sqrt

rng = np.random.default_rng(26122026)
nopt = 0
worst = [0.0, 0.0]
for m in range(2, 7):
    # All rankings and allowed recipients. No voter-group model imposed.
    profiles = np.asarray(list(itertools.permutations(range(m))))
    ranks = np.argsort(profiles, axis=1)
    vote, give = np.where(ranks >= ranks[:, 0, None])
    win = (ranks[vote, 0] < ranks[vote, 1]).astype(float)
    costs = [win]
    for size in range(1, m):
        # c in first size non-winner IDs. Require w below every member.
        costs.append(
            -(
                (np.max(ranks[vote, 1 : size + 1], axis=1) < ranks[vote, 0])
                & (np.min(ranks[vote, 1 : size + 1], axis=1) == 0)
            ).astype(float)
        )
    scores = [np.array([float(i < k) for i in range(m)]) for k in range(1, m + 1)]
    for z in range(16):
        s = np.sort(rng.uniform(0.01, 1, m))[::-1]
        s = s / s[0]
        if z < 5:
            s[-1] = 0
        if 5 <= z < 10:
            s[-2:] = 0
        if s[0]:
            scores.append(s)
    for s in scores:
        K = sum(s[:-1])
        g = s[-2]
        beta = (
            0.5
            if m == 2
            else min(
                (K * r + g * t) / (K * K - g + (K + 1) * r + (K + g) * t)
                for r, t in zip(s[:-2], s[1:-1])
            )
        )
        A = K / (K + 1)
        mat = (s[ranks[vote]] / sum(s) - np.eye(m)[give]).T
        mat[-1, :] = 1
        target = np.zeros(m)
        target[-1] = 1
        values = []
        for c in costs:
            sol = linprog(c, A_eq=mat, b_eq=target, method="highs")
            assert sol.success
            values.append(sol.fun)
            nopt += 1
        err = abs(values[0] - beta), abs(-min(values[1:]) - A)
        assert max(err) < 1e-8, (m, s, values, beta, A)
        worst = list(np.maximum(worst, err))
    print(m, len(scores), "scores", len(vote), "variable LP")
print(nopt, worst)
