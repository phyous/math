# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.6.0", "scipy==1.18.1"]
# ///
"""Independent numerical optimization of transfers and sales over binary and fractional tables."""

from itertools import product

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp


def solve(values, M, probability, post, strong, discrete, weights=None):
    V = np.array(values, dtype=float)
    n, d = V.shape
    if weights is None:
        weights = [1] * n
    size = n * 2 * (d + 2)
    z = np.eye(size).reshape((n, 2, d + 2, size))
    x = z[:, :, :d, :]
    paid = z[:, :, d, :]
    receipts = z[:, :, d + 1, :]
    integer = np.zeros(size).reshape((n, 2, d + 2))
    integer[:, :, :d] = int(discrete)
    lo = np.full_like(integer, -np.inf)
    lo[:, :, :d] = 0
    rows = []
    lower = []
    upper = []

    def add(r, l=0, u=np.inf):
        rows.append(r)
        lower.append(l)
        upper.append(u)

    c = np.zeros(size)
    a, b = probability
    for i, j in product(range(n), range(2)):
        add(sum(x[i, j]), 1, 1)
        add(paid[i, j] - receipts[i, j], 0, 0 if strong else np.inf)
        bu = V[i] @ x[i, j] - paid[i, j]
        su = receipts[i, j] - j * M * sum(x[i, j, 1:])
        if post:
            add(bu)
            add(su)
        c -= weights[i] * (a if j else b) * (bu + su)
    for i in range(n):
        utility = [
            sum(w * (V[i] @ x[k, j] - paid[k, j]) for j, w in enumerate([b, a]))
            for k in range(n)
        ]
        add(utility[i])
        for k in range(n):
            if i != k:
                add(utility[i] - utility[k])
    for j in range(2):
        utility = [
            sum(
                weights[i] * (receipts[i, k] - j * M * sum(x[i, k, 1:]))
                for i in range(n)
            )
            for k in range(2)
        ]
        add(utility[j])
        add(utility[j] - utility[1 - j])
    res = milp(
        c,
        integrality=integer.flatten(),
        bounds=Bounds(lo.flatten(), np.inf),
        constraints=LinearConstraint(np.array(rows), np.array(lower), np.array(upper)),
        options={"mip_rel_gap": 1e-9, "time_limit": 15},
    )
    assert res.success
    return -res.fun


def main():
    num = 0
    for a, b in [(1, 1), (3, 1), (1, 4)]:
        for n, edges, h in [
            (2, [(0, 1)], 0),
            (2, [(0, 1)], 1),
            (3, [(0, 1), (1, 2), (0, 2)], 1),
        ]:
            A = 2 * n + len(edges)
            r = 3
            B = 2 * A * (r + 1) ** 2
            lows = [B // (i + 1) for i in range(1, r + 1)]
            R = A - h
            U = sum(lows)
            M = B + R + U
            H = M + (b / a) * U
            vals = [[0, y] + [0] * n for y in lows + [H]]
            vals += [[0, 0] + [2 * int(i == v) for i in range(n)] for v in range(n)]
            vals += [[0, 0] + [int(i in e) for i in range(n)] for e in edges]
            F = b * (U + H + A) + a * (H - M)
            for post, strong, discrete in product([0, 1], repeat=3):
                obs = solve(vals, M, (a, b), post, strong, discrete)
                expect = F - (b * U if discrete and (h == 0 or n == 3) else 0)
                assert abs(obs - expect) < 1e-5, (
                    n,
                    h,
                    a,
                    b,
                    post,
                    strong,
                    discrete,
                    obs,
                    expect,
                )
                num += 1
    for weights in [[1, 1], [1, 2, 7], [1, 1, 1, 1, 1], [1, 1.1, 4.3, 9, 12]]:
        B, R = 50, 1
        ys = [B / sum(weights[: i + 1]) for i in range(1, len(weights))]
        U = sum(w * y for w, y in zip(weights[1:], ys))
        M = B + R + U
        for a, b in [(1, 1), (3, 1), (1, 4)]:
            H = M + (b / a) * U
            vals = [[0, H]] + [[0, y] for y in ys]
            F = b * (U + H) + a * (H - M)
            for post, strong, discrete in product([0, 1], repeat=3):
                obs = solve(vals, M, (a, b), post, strong, discrete, weights)
                expect = F - b * U * (1 if discrete else R / (B + R))
                assert abs(obs - expect) < 1e-5 if discrete else obs >= expect - 1e-5
                num += 1
    print("Independent numerical MILP and LP checks:", num)


if __name__ == "__main__":
    main()
