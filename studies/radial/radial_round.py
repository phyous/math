# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0"]
# ///
"""Loss over a rooted tree plus r cut paths. Uses exact arithmetic for the
approximation guarantee. Direct signed tree currents serve as the reference.
Run directly with the dependencies above.
"""

from itertools import product, combinations
from math import isqrt, prod
from random import Random
import numpy as np

rng = Random(99589)


def quadratic(parent, load, R, arms, constant=0):
    # Root is 0 and is its own parent. Each arm is (u,v,load-list,R-list).
    # Pruned leaf costs enter constant. The non-cut tree can include chains.
    def up(v):
        s = set()
        while v:
            assert v not in s
            s.add(v)
            v = parent[v]
        return s

    def norm(x):
        return sum(r * t * t for r, t in zip(R, x))

    n = len(load)
    sub = [sum(load[j] for j in range(n) if i in up(j)) for i in range(n)]
    curves = []
    for u, v, d, c in arms:
        choices = [0]
        for t in d:
            choices.append(choices[-1] + t)
        A = up(u)
        B = up(v)
        left = [int(i in A) - int(i in B) for i in range(n)]
        right = [choices[-1] * int(i in B) for i in range(n)]
        a = norm(left) + sum(c)
        h = sum(r * x * y for r, x, y in zip(R, left, right)) - sum(
            x * y for x, y in zip(c, choices)
        )
        z = norm(right) + sum(r * t * t for r, t in zip(c, choices))
        curves.append((a, h, z, choices))
        sub = [x + y for x, y in zip(sub, right)]
    Y = [(0,) * n for _ in arms]
    for i, (u, v, d, c) in enumerate(arms):
        A = up(u)
        B = up(v)
        Y[i] = tuple(int(j in A) - int(j in B) for j in range(n))
    # Q[0]+sum(2*h_i*x_i+a_i*x_i^2)+2 sum_{i<j} G_ij*x_i*x_j
    zero = (
        constant
        + norm(sub)
        + sum(sum(r * x * x for r, x in zip(arm[3], t[3])) for t, arm in zip(curves, arms))
    )
    lin = [
        sum(r * v * w for r, v, w in zip(R, sub, y)) - sum(x * z for x, z in zip(arm[3], t[3]))
        for y, t, arm in zip(Y, curves, arms)
    ]
    G = [
        (i, j, sum(f * v * w for f, v, w in zip(R, Y[i], Y[j])))
        for i, j in combinations(range(len(arms)), 2)
    ]
    G = [t for t in G if t[2]]
    original = [sum(load[j] for j in range(n) if i in up(j)) for i in range(n)]
    lower = (
        constant
        + norm(original)
        + sum(min(a * x * x + 2 * h * x + z for x in dom) for a, h, z, dom in curves)
    )
    return curves, zero, lin, G, lower


def evalq(model, xs):
    curves, zero, lin, G, S = model
    return (
        zero
        + sum(x * (a * x + 2 * l) for (a, h, z, d), l, x in zip(curves, lin, xs))
        + 2 * sum(v * xs[i] * xs[j] for i, j, v in G)
    )


def thin(model, num, den):
    curves, zero, lin, G, S = model
    assert 0 < num <= den
    k = len(curves)
    if k == 0:
        return {()}
    if S == 0:
        return {tuple(min(dom, key=lambda x: a * x * x + 2 * h * x + z) for a, h, z, dom in curves)}
    out = set()
    tau = S
    while tau <= (k + 1) * S:
        bins = []
        for a, h, z, d in curves:
            bank = {}
            for x in d:
                j = isqrt((a * x + h) ** 2 * k * den // (a * tau * num))
                if a * x + h < 0:
                    j = -j
                bank.setdefault(j, []).append(x)
            bins.append(
                [(j * j, u) for j, line in bank.items() for u in sorted({min(line), max(line)})]
            )

        def visit(i, cost, xs):
            if i == k:
                out.add(xs)
                return
            for j, x in bins[i]:
                if (cost + j) * num <= 2 * k * den:
                    visit(i + 1, cost + j, xs + (x,))

        visit(0, 0, ())
        tau *= 2
    return out


def direct(parent, load, R, arms, constant, indices):
    edges = [(i, p, R[i], False) for i, p in enumerate(parent) if i]
    b = list(load)
    for (u, v, d, c), index in zip(arms, indices):
        path = [u] + list(range(len(b), len(b) + len(d))) + [v]
        b += list(d)
        for a, (i, j, r) in enumerate(zip(path, path[1:], c)):
            edges.append((i, j, r, a == index))
    adj = [[] for _ in b]
    for i, j, r, omit in edges:
        if not omit:
            adj[i].append((j, r))
            adj[j].append((i, r))
    order = [(0, 0, 0)]
    for i, p, r in order:
        for j, t in adj[i]:
            if j != p:
                order.append((j, i, t))
    assert len(order) == len(b)
    for i, p, r in order[:0:-1]:
        b[p] += b[i]
        constant += b[i] ** 2 * r
    return constant


def small():
    cuts = 0
    loops = 0
    trials = 0
    for _ in range(900):
        k = rng.randint(1, 4)
        n = rng.randint(2, 7)
        p = [0] + [rng.randrange(i) for i in range(1, n)]
        b = [0] + [rng.randrange(7) for i in range(1, n)]
        R = [0] + [rng.randint(1, 40) for i in range(1, n)]
        arms = []
        for i in range(k):
            u = rng.randrange(n)
            v = rng.randrange(n)
            loops += u == v
            d = [rng.randrange(7) for i in range(rng.randint(2, 5))]
            arms.append((u, v, d, [rng.randint(1, 24) for _ in range(1 + len(d))]))
        const = rng.randint(0, 10)
        model = quadratic(p, b, R, arms, const)
        best = 10**38
        for idx in product(*(range(len(c)) for u, v, d, c in arms)):
            xs = [c[3][i] for i, c in zip(idx, model[0])]
            score = evalq(model, xs)
            assert score == direct(p, b, R, arms, const, idx)
            best = min(best, score)
            cuts += 1
        assert model[-1] <= best <= (k + 1) * model[-1]
        for den in (1, 4, 20):
            value = min(evalq(model, x) for x in thin(model, 1, den))
            assert best <= value and value * den <= (den + 1) * best
            trials += 1
    print("random fixed trees", 900, "literal cuts", cuts, "loop arms", loops, "guarantees", trials)


def broadcast():
    # Systematically test rounding on long paths with uneven weights.
    largest = (0,)
    for i in range(8):
        p = [0, 0, 1, 1, 2, 0, 5]
        b = [0] + [rng.randint(1, 10) for _ in p[1:]]
        R = [0] + [rng.randint(1, 4000) for _ in p[1:]]
        arms = [
            (u, v, [rng.randint(1, 6) for _ in range(40)], [rng.randint(1, 10) for _ in range(41)])
            for u, v in [(4, 3), (2, 6), (4, 5), (6, 3)]
        ]
        M = quadratic(p, b, R, arms)
        # All current squares, their weighted sum and expanded terms fit 64 bits.
        D = M[0]
        Z = np.ix_(*(np.array(e[3], dtype=np.int64) for e in D))
        assert sum(b) + sum(sum(d) for u, v, d, c in arms) < 1200 and max(R) <= 4000
        full = evalq(M, Z)
        ix = np.unravel_index(full.argmin(), full.shape)
        opt = int(full[ix])
        assert opt == direct(p, b, R, arms, 0, ix)
        for den in (1, 10, 100):
            choices = thin(M, 1, den)
            score, xs = min((evalq(M, x), x) for x in choices)
            assert opt <= score and score * den <= (den + 1) * opt
            largest = max(largest, ((score - opt) / opt, i, den, score, opt, len(choices)))
            if not i:
                print(
                    "example 0",
                    den,
                    "input",
                    full.size,
                    "evaluated",
                    len(choices),
                    "exact",
                    opt,
                    "got",
                    score,
                )
    print("largest fractional gap, instance, denominator, result, optimum, checks", largest)


if __name__ == "__main__":
    small()
    broadcast()
