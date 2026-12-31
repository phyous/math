"""Exact message-cost curve for an integer-demand stress family. Python 3.10+."""

from fractions import Fraction as F
from functools import lru_cache


@lru_cache(maxsize=None)
def profiles(k, step=F(1, 100)):
    r = F(97, 100) ** k
    return tuple((u * step, step * ((1 - u * step / r) // step)) for u in range(int(r / step) + 1))


def solve(k, M=16, g=0, eta=0, step=F(1, 100)):
    r = F(97, 100) ** k
    seq = profiles(k, step)
    n = len(seq)
    L = [max(q - g, 0) / r for q, h in seq]
    U = [1 + eta - h - q for q, h in seq]
    assert all(0 <= q / r <= 1 - h <= 1 for q, h in seq)
    assert sorted(L) == L and sorted(U) == U
    # Cost A[i][j] is minimum fast reserve for a single action on i..j.
    # Endpoints move right, so a threshold is feasible iff greedy uses <= M groups.
    A = [[max((1 - r) * l - u, 0) for l in L] for u in U]

    def group(d):
        out = []
        i = 0
        while i < n:
            j = i
            while j + 1 < n and A[i][j + 1] <= d:
                j += 1
            out.append((i, j))
            i = j + 1
        return out

    from bisect import bisect_left

    costs = sorted({d for a in A for d in a}, reverse=True)
    p = bisect_left(costs, M + 1, key=lambda d: len(group(d)))
    delta = costs[p - 1]
    assert p and 0 <= delta <= F(1, M)
    if delta > 0:
        assert p < len(costs) and len(group(costs[p])) > M
    sol = []
    for i, j in group(delta):
        v = max(F(0), L[j] - delta)
        assert 0 <= v <= 1
        for t in range(i, j + 1):
            q, h = seq[t]
            # Spend the available fast budget at slot k, subject to power 1.
            y = min(F(1), r * (v + delta))
            x = 1 + q - y
            assert 0 <= x <= 1 + g and v + x + h <= 2 + eta
            assert 0 <= y <= 1 and 1 - v + y / r <= 1 + delta
        sol.append((i, j, v))
    assert len(sol) <= M
    # At d just below the positive threshold, certify M+1 disjoint intervals.
    if delta > 0:
        cert = [0]
        for j in range(1, n):
            if A[cert[-1]][j] >= delta:
                cert.append(j)
        assert len(cert) > M
        for i, j in zip(cert, cert[1:]):
            assert (1 - r) * L[j] - U[i] >= delta
    return delta, sol


if __name__ == "__main__":
    for g, eta in [
        (0, 0),
        (F(1, 100), 0),
        (F(1, 100), F(1, 500)),
        (F(1, 100), F(1, 100)),
        (F(2, 100), 0),
    ]:
        rows = [(solve(k, 16, g, eta)[0], k) for k in range(1, 61)]
        d, k = max(rows)
        print(
            "slow power +",
            g,
            "energy +",
            eta,
            "max of k=1..60",
            k,
            "profiles",
            len(profiles(k)),
            float(d),
            "at 60",
            float(rows[59][0]),
            "at 37",
            float(rows[36][0]),
        )
        if d > 0:
            print(" message groups at maximum", [(i, j) for i, j, _ in solve(k, 16, g, eta)[1]])
    print("PASS")
