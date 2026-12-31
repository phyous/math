"""Independent exact witness search by telescoping swaps and Fourier-Motzkin."""

from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement, pairwise, product


def fm(A, n):
    # A row [b,a1,...,an] means b+a*x >= 0.
    if n == 0:
        return [] if all(row[0] >= 0 for row in A) else None
    lo = []
    hi = []
    B = []
    for row in A:
        v = row[-1]
        if v > 0:
            lo.append([r / v for r in row[:-1]])
        if v < 0:
            hi.append([-r / v for r in row[:-1]])
        if v == 0:
            B.append(row[:-1])
    B += [[x + y for x, y in zip(l, h)] for l in lo for h in hi]
    y = fm(B, n - 1)
    if y is None:
        return
    calc = lambda row: sum(x * y for x, y in zip([F(1)] + y, row))
    return y + [max(-calc(row) for row in lo)]


def greedy(P, d, perm):
    x = [F(0)] * 3
    for i in perm:
        x[i] = min(P[i], d)
        d -= x[i]
    return x


@lru_cache(None)
def build(P, rho, d):
    ans = []
    for swaps in ((0, 1, 0), (1, 0, 1)):
        seq = [[2, 1, 0]]
        for i in swaps:
            nxt = seq[-1][:]
            nxt[i], nxt[i + 1] = nxt[i + 1], nxt[i]
            seq.append(nxt)
        C = [
            [[x / rho[i] ** t for i, x in enumerate(greedy(P, d[t], order))] for order in seq]
            for t in range(len(d))
        ]
        for slots in combinations_with_replacement(range(len(d)), 3):
            A = [
                [
                    F(
                        -sum(
                            sum(C[t][sum(s < t for s in slots)][i] for t in range(len(d)))
                            for _ in [1]
                        )
                    )
                ]
                + [C[s][j][i] - C[s][j + 1][i] for j, s in enumerate(slots)]
                for i in range(3)
            ]
            for i in range(3):
                u = [F(j == i) for j in range(3)]
                A += [[F(0)] + u, [F(1)] + [-x for x in u]]
                if i and slots[i] == slots[i - 1]:
                    A.append([F(0)] + [F(j == i - 1) - F(j == i) for j in range(3)])
            ans.append((A, seq, slots, C, swaps))
    return ans


def find(P, rho, d, E):
    for A, seq, slots, C, swaps in build(P, rho, d):
        b = [row[::] for row in A]
        for i in range(3):
            b[i][0] += E[i]
        y = fm(b, 3)
        if y is None:
            continue
        times = [F(0)] + [s + 1 - a for s, a in zip(slots, y)] + [F(len(d))]
        assert times == sorted(times)
        use = [F(0)] * 3
        amounts = []
        for j, (a, b) in enumerate(pairwise(times)):
            for t in range(len(d)):
                length = max(F(0), min(b, t + 1) - max(a, t))
                for i in range(3):
                    use[i] += length * C[t][j][i]
            if j < 3:
                i = seq[j][swaps[j]]
                amounts.append((i, use[i]))
        assert all(x <= e for x, e in zip(use, E))
        return amounts, seq
    raise AssertionError((P, rho, d, E))


def play(P, rho, d, E, eps, amounts, seq):
    m = [0] + [-(-i // eps) for i in [1, 2]]
    h = [0] + [E[i] / m[i] for i in [1, 2]]
    limits = []
    for i, x in amounts:
        count = sum(k == i for k, _ in limits) + 1
        limits.append((i, h[i] * (count + x // h[i])))
    a = 0
    use = [F(0)] * 3
    skips = 0
    for t, load in enumerate(d):
        w = F(1)
        while w > 0:
            rate = [x / rho[i] ** t for i, x in enumerate(greedy(P, load, seq[a]))]
            dt = w
            for i, b in limits[a:]:
                if rate[i] > 0:
                    dt = min(dt, (b - use[i]) / rate[i])
            assert dt > 0
            use = [x + dt * r for x, r in zip(use, rate)]
            w -= dt
            j = max([a] + [l + 1 for l, (i, b) in enumerate(limits) if use[i] >= b])
            skips += max(0, j - a - 1)
            a = j
    assert use[0] <= E[0] and all(x <= (1 + eps) * e for x, e in zip(use, E))
    return skips, any(x > e for x, e in zip(use, E))


N = S = H = 0
for rho in [(F(1), F(2, 3), F(1, 3)), (F(4, 5), F(4, 5), F(4, 5)), (F(3, 4), F(2, 3), F(2, 3))]:
    P = (F(1), F(1), F(3, 2))
    schedules = list(product(*[[F(k, 2) for k in range(int(2 * p) + 1)] for p in P]))
    cases = set()
    for x, y in product(schedules, repeat=2):
        d = (sum(x), sum(y))
        E = tuple(x[i] + y[i] / rho[i] for i in range(3))
        if min(E) > 0:
            cases.add((d, E))
    for d, E in sorted(cases):
        amounts, seq = find(P, rho, d, E)
        N += 1
        for eps in [F(1, 2), F(1, 3), F(1, 7)]:
            s, h = play(P, rho, d, E, eps, amounts, seq)
            S += s
            H += h
print("distinct feasible cases", N, "decoder trials", 3 * N, "skips", S, "used reserve", H)
