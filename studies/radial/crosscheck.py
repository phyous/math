"""Independent two-edge-openings certificate by fundamental-cycle evaluation.
No variance bound is used. Every connected cut pair fixes x,y by a 2x2 system.
For each fixed first cut we solve the one-dimensional energy minimization exactly.
"""

from itertools import combinations, product
from math import gcd, isqrt, prod
from bisect import bisect_left
from fractions import Fraction
import random


def qpoly(A, B, C, x, y):
    return A * x * x + B * y * y + C * x * y


def solve(a, b, gap):
    D = 2 * a * b
    g = 2 if gap else 1
    steps = [[a] * (D // a), ([b] + [a] * (b * (g - 1)) + [b] * (a - 1)) * (2 // g)]
    assert all(sum(s) == D for s in steps)
    U = sum((len(s) + 1) * D**2 for s in steps)
    L = (U // (a - b) + 1) * (a - b)
    # expressions for five directed path edge flows in x,y variables.
    A = [1, -1, 0, 1, 0]
    B = [0, 1, -1, 0, 1]
    M = []
    for number, endpoint in enumerate((1, 0, 1)):
        w = L * (D // 2) * endpoint // (a - b)
        h = [b] * (L - 1)
        for i in reversed(range(1, L)):
            if w >= i:
                w -= i
                h[i - 1] = a
        assert w == 0
        v = [b + D * int(number > 0)]
        for d in reversed(h):
            v.append(v[-1] + d)
        M.append(v[::-1])
    threshold = U + sum(sum((x + (1 - i) * (D // 2)) ** 2 for x in v) for i, v in enumerate(M))
    H = []
    for h in steps:
        u = [0]
        for d in h:
            u.append(u[-1] - d)
        H.append(u)
    F = M + H
    P, Q, T, J, K, N = map(
        sum,
        zip(
            *(
                (
                    len(f) * u * u,
                    len(f) * v * v,
                    2 * len(f) * u * v,
                    2 * sum(f) * u,
                    2 * sum(f) * v,
                    sum(x * x for x in f),
                )
                for f, u, v in zip(F, A, B)
            )
        ),
    )

    def energy(x, y):
        return qpoly(P, Q, T, x, y) + J * x + K * y + N

    best = 10**100
    count = 0
    good = []
    for i, j in combinations(range(5), 2):
        det = A[i] * B[j] - A[j] * B[i]
        if not det:
            continue
        assert abs(det) == 1
        count += len(F[i]) * len(F[j])
        dx, dy = B[i] * det, -A[i] * det
        aa = qpoly(P, Q, T, dx, dy)
        assert aa > 0
        arr = sorted(F[j])
        for c in F[i]:
            x, y = -c * B[j] * det, A[j] * c * det
            bb = 2 * (P * x * dx + Q * y * dy) + T * (x * dy + y * dx) + J * dx + K * dy
            t = bisect_left(arr, (-bb + 2 * aa - 1) // (2 * aa))
            for h in arr[max(0, t - 2) : t + 2]:
                val = energy(x + dx * h, y + dy * h)
                best = min(best, val)
                if val <= threshold:
                    good.append((i, j, c, h))
    assert len(good) == int(not gap)
    assert not good or good == [(3, 4, -D // 2, -D // 2)]
    print(a, b, "gap", g, "L", L, "trees", count, "margin", best - threshold, good)


def approx():
    # Generic rooted tree plus two injectors, sharing several edges.
    random.seed(128337)
    nfail = zero = negative = 0
    worst = Fraction(1)
    for it in range(400):
        n = 2
        paths = [[0, random.randrange(3, 6), random.randrange(6, 10)] for _ in range(4)]
        # Any overlap has nonnegative flows. Paths need not themselves form a tree.
        V = [[0] + [random.choice([0, 1, 2, 5, 11, 17, 997]) for _ in range(7)] for _ in range(n)]
        for v in V:
            for j in range(1, len(v)):
                v[j] += v[j - 1]
        R = [random.choice([1, 3, 10**12, 2**240]) for _ in range(10 + n * 8)]
        base = [random.choice([0, 0, 1, 3, 197]) for _ in range(10)] + [0] * 16
        if not it % 17:
            base = [0] * 26

        def loss(w):
            return sum(a * a * r for a, r in zip(w, R))

        def z(i, x):
            f = [0] * 26
            f[10 + 8 * i : 18 + 8 * i] = [x - p for p in V[i]]
            for e in paths[2 * i]:
                f[e] += x
            for e in paths[2 * i + 1]:
                f[e] += V[i][-1] - x
            return f

        def cost(t):
            return loss(list(map(sum, zip(base, z(0, t[0]), z(1, t[1])))))

        P = min(map(cost, product(*V)))
        S = loss(base) + sum(min(loss(z(i, x)) for x in V[i]) for i in range(n))
        assert S <= P <= 3 * S
        if S == 0:
            zero += 1
            continue
        eps = random.choice([Fraction(1, 17), Fraction(1, 5), Fraction(1)])
        T = S
        while 2 * T <= P:
            T *= 2
        bins = []
        for i, v in enumerate(V):
            U, W, D = [loss(z(i, x)) for x in (0, 1, -1)]
            a = (W + D) // 2 - U
            center = Fraction(D - W, 4 * a)
            d = {}
            for x in v:
                j = isqrt(int(a * n * (x - center) ** 2 / (eps * T)))
                if x < center:
                    j = -j
                d.setdefault(j, []).append(x)
            bins.append([(j, k) for j, w in d.items() for k in set((min(w), max(w)))])
        p = min(cost((x, y)) for (i, x), (j, y) in product(*bins) if (i * i + j * j) * eps <= 4)
        assert P <= p <= (1 + eps) * P
        nfail += int(p > P)
        worst = max(worst, Fraction(p, P))
    print("approximate real misses", nfail, "max ratio", float(worst), "zero", zero)


if __name__ == "__main__":
    for a, b in ((3, 2), (5, 2), (7, 4)):
        for gap in (False, True):
            solve(a, b, gap)
    approx()
