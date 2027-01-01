# /// script
# requires-python = ">=3.12"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Challenge the predicted noise crossover at finite counting fields.

Enumerate oriented trees of the active ground graph instead of solving
for its stationary law. Enclose the dominant eigenvalue of each tilted
128-state generator using a strict test vector and interval arithmetic.
No numerical eigenvalue sorting or finite differences.
"""

from itertools import combinations
from math import prod

from flint import arb, arb_mat, ctx

ctx.prec = 400
sites = range(7)
words = list(range(128))
frozen = 73


def positions(x):
    return [i for i in sites if x >> i & 1]


def level(x):
    s = positions(x)
    return 6 - 2 * len(s) + sum(j - i <= 2 for i, j in combinations(s, 2))


def offset(x):
    return sum(7 - j + i for i, j in combinations(positions(x), 2))


def moves(x):
    yield x ^ 1
    yield x ^ 64
    for i in range(6):
        if ((x >> i) & 3) in (1, 2):
            yield x ^ (3 << i)


def cost(x, y):
    # Affinity 2, residual potential at range r equals (7-r)/20.
    shift = y.bit_count() - x.bit_count()
    return offset(y) - offset(x) + (-20 if x ^ y == 1 else 20) * shift


def rate(h):
    if not h:
        return arb(1)
    x = arb(h) / 20
    return x / x.expm1()


def transfer(x, y):
    # Count only the bond between sites 3 and 4 (numbering from 1).
    return ((x >> 2) & 1) - ((y >> 2) & 1) if x ^ y == 12 else 0


def reduction():
    active = {x for x in words if level(x) == 0 and x != frozen}
    assert len(active) == 14 and min(map(level, words)) == 0
    e = [(x, y) for x in active for y in moves(x) if y in active and y > x]
    assert len(e) == 14
    weights = {x: arb(0) for x in active}
    for skip in e:
        for root in active:
            parent = {root: None}
            queue = [root]
            for x in queue:
                for y in moves(x):
                    if y in parent or y not in active or (min(x, y), max(x, y)) == skip:
                        continue
                    queue.append(y)
                    parent[y] = x
            if len(parent) == len(active):
                weights[root] += prod(
                    rate(cost(x, y)) for x, y in parent.items() if y is not None
                )
    mass = sum(weights.values())
    p = {x: w / mass for x, w in weights.items()}
    j = sum(
        p[x] * rate(cost(x, y)) * transfer(x, y)
        for x in active
        for y in moves(x)
        if y in active
    )
    a, b = arb(0), arb(0)
    for y in moves(frozen):
        if level(y) != 1:
            continue
        sinks = {x for x in moves(y) if not level(x)}
        if len(sinks) < 2:
            continue
        assert len(sinks) == 2 and frozen in sinks
        u = next(iter(sinks - {frozen}))
        a += (-arb(cost(frozen, y)) / 20).exp() / 2
        b += p[u] * (-arb(cost(u, y)) / 20).exp() / 2
    assert j > 0 and a > 0 and b > 0
    return a, b, j


def test(T, w, limit):
    eps = T * arb(-T).exp()
    z = eps * w
    g = arb_mat(128, 128)
    for x in words:
        for y in moves(x):
            k = rate(20 * T * (level(y) - level(x)) + cost(x, y))
            g[x, y] = k * (z * transfer(x, y)).exp()
            g[x, x] -= k
    rhs = arb_mat([[eps] for _ in words])

    def check(r, sign):
        # v=(eps*r*I-G)^-1 eps*1. The sign of v gives a positive
        # super- or sub-eigenvector after multiplying it by sign.
        m = -g
        for i in words:
            m[i, i] += r * eps
        v = m.solve(rhs)
        return all(sign * v[i, 0] > 0 for i in words)

    for percent in (0.1, 0.25, 0.5, 1, 2, 4, 8, 16):
        gap = abs(limit) * arb(str(percent)) / 100
        if check(limit + gap, 1) and check(limit - gap, -1):
            return percent
    raise AssertionError((T, w, limit))


if __name__ == "__main__":
    a, b, j = reduction()
    print("opening, closing, active flow", *(u.str(12) for u in (a, b, j)), flush=True)
    for w in (-8, 2, 25):
        q = j * w - a - b
        limit = (q + (q * q + 4 * a * j * w).sqrt()) / 2
        print("w, predicted scaled pressure", w, limit.str(12), flush=True)
        for T in (20, 40, 80):
            margin = test(T, w, limit)
            print("T and certified relative percent envelope", T, margin, flush=True)
            assert margin <= 40 / T
