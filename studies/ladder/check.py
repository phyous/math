"""Independent greedy-process recursion, run integrals and uniform enumeration."""

from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from math import comb


def greedy(n):
    # State consists of currently available vertices. Average the possible
    # first choices without imposing the structure of the final vacancies.
    neighborhood = []
    for v in range(2 * n):
        mask = (1 << v) | (1 << (v ^ 1))
        if v >= 2:
            mask |= 1 << (v - 2)
        if v + 2 < 2 * n:
            mask |= 1 << (v + 2)
        neighborhood.append(mask)

    @cache
    def dfs(mask):
        if mask == 0:
            return {0: Q(1)}
        out = defaultdict(Q)
        size = mask.bit_count()
        for v, m in enumerate(neighborhood):
            if mask & (1 << v):
                for covered, p in dfs(mask & ~m).items():
                    out[covered | (1 << (v // 2))] += p / size
        return dict(out)

    out = dfs(2 ** (2 * n) - 1)
    dfs.cache_clear()
    return {(2**n - 1) ^ k: v for k, v in out.items()}


@cache
def run(m, left, right):
    # Weight integral for a run of m occupied columns. Recurse on the
    # largest priority. It dominates all factors whose mask includes it.
    full = 2**m - 1
    masks = [full & ((1 << i) | (1 << (i + 1)) | ((1 << i) >> 1)) for i in range(m)]
    if left:
        masks.append(1)
    if right:
        masks.append(1 << (m - 1))

    @cache
    def integrate(S):
        if not S:
            return Q(1)
        power = sum((S & b) == b for b in masks)
        return sum(integrate(S ^ (1 << i)) for i in range(m) if S & (1 << i)) / (
            power + S.bit_count()
        )

    ans = integrate(full)
    integrate.cache_clear()
    return ans


def patterns(n):
    out = {}
    for mask in range(1 << max(0, n - 2)):
        if mask & (mask >> 1):
            continue
        gaps = [-1] + [i + 1 for i in range(n - 2) if mask & (1 << i)] + [n]
        prob = Q(2)
        for j in range(1, len(gaps)):
            prob *= run(gaps[j] - gaps[j - 1] - 1, j > 1, j + 1 < len(gaps))
        out[mask << 1] = prob
    return out


def envelope(m):
    b = [Q(1)]
    a = b
    for _ in range(m):
        a, b = (
            b,
            [
                ((2 * b[k] if k < len(b) else 0) + (a[k - 1] if k else 0)) / Q(3)
                for k in range(len(a) + 1)
            ],
        )
    return b


def exact(n):
    p = patterns(n)
    assert sum(p.values()) == 1
    if n <= 10:
        assert p == greedy(n)
    prob = []
    for mask, q in p.items():
        for j in range(1, n - 1):
            if mask & (1 << j):
                q0 = p[mask ^ (1 << j)]
                prob.append(q / (q + q0))
    assert all(q <= Q(1, 3) for q in prob)
    if n >= 7:
        assert max(prob) == Q(1, 3)
    if n == 1:
        return
    m = n - 2
    u = [Q(comb(m - k + 1, k), len(p)) for k in range((m + 1) // 2 + 1)]
    g = [sum(q for w, q in p.items() if w.bit_count() == k) for k in range(len(u))]
    b = envelope(m)
    assert len(b) == len(u)
    assert sum(u) == sum(b) == sum(g) == 1
    for k in range(1, len(u)):
        assert sum(g[k:]) <= sum(b[k:]) < sum(u[k:])
    if n in (3, 4, 7, 10, 14):
        print(f"n={n}, vacancy patterns {len(p)}, max conditional {max(prob)}")
        print("full occupancy, greedy and static", float(g[0]), float(u[0]))
        print(
            "mean occupied columns",
            *(float(sum((n - k) * q for k, q in enumerate(t))) for t in (g, u)),
        )


if __name__ == "__main__":
    assert __debug__
    for n in range(1, 15):
        exact(n)
    assert run(1, True, True) == Q(1, 4)
    assert run(3, True, True) == Q(1, 8)
    print("priority integrals through 14, direct sequential recursion through 10 passed")
