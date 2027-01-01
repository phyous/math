"""Finite recovery games, with rational geometry and all allowed replies.
The tests use small clouds of candidates, not a fine net of the whole disk.
"""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import ceil, log
from random import Random


def norm(v):
    return sum(x * x for x in v)


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def affine(points, weights):
    return tuple(sum(v * w for v, w in zip(row, weights)) for row in zip(*points))


def ball(P):
    # Enumerate one-point centers, diameters, and acute circumcircles.
    choices = []
    for k in range(1, len(P) + 1):
        for I in combinations(range(len(P)), k):
            if k == 1:
                w = (F(1),)
            elif k == 2:
                w = (F(1, 2),) * 2
            elif k == 3:
                i, j, l = I
                v, u = sub(P[j], P[i]), sub(P[l], P[i])
                a, b, c = norm(v), dot(v, u), norm(u)
                det = a * c - b * b
                if not det:
                    continue
                s, t = c * (a - b) / (2 * det), a * (c - b) / (2 * det)
                w = (1 - s - t, s, t)
            else:
                raise AssertionError
            if min(w) < 0:
                continue
            m = affine([P[i] for i in I], w)
            r2 = norm(sub(P[I[0]], m))
            if all(norm(sub(x, m)) <= r2 for x in P):
                choices.append((r2, m, I, w))
    r2, m, I, w = min(choices)
    assert all(v[0] == r2 and v[1] == m for v in choices)
    W = [F()] * len(P)
    for i, v in zip(I, w):
        W[i] = v
    assert sum(W) == 1 and sum(norm(x) * p for x, p in zip(P, W)) - norm(m) == r2
    return r2, m, W


def indices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def subsets(mask):
    x = mask
    while x:
        yield x
        x = (x - 1) & mask


def parameters(m, r, t2):
    d = max(1, ceil(2 * m * t2))
    g = r**4 / (32 * m * m)
    e = g / 128
    p = g / (8 * 2 ** (d + 1))
    return d, g, e, p


def game(P, r, t2, cnt):
    m = 2
    assert all(norm(x) <= 1 for x in P) and 0 < t2 <= F(1, 2)
    n = len(P)
    d, g, e, p = parameters(m, r, t2)
    target = (r - e) ** 2
    sep = 2 * r * r * d / m + g
    # Rational upper bound for the square of twice the inflated noise.
    noise2 = 4 * t2 * r * r + 8 * e + 4 * e * e
    assert sep > noise2, "projected margin cannot absorb the noise"
    dist = [[norm(sub(x, y)) for y in P] for x in P]
    far = [sum(1 << j for j, z in enumerate(row) if z >= sep) for row in dist]
    data = {}
    for k in (1, 2, 3):
        for I in combinations(range(n), k):
            r2, c, w = ball([P[i] for i in I])
            data[sum(1 << i for i in I)] = (r2, c, dict(zip(I, w)))
    bad = {h for h, (r2, _, _) in data.items() if r2 > target}
    if bad and min(x.bit_count() for x in bad) == 3:
        cnt["triple only"] += 1
    cnt["bad initial"] += len(bad)

    @lru_cache(None)
    def query(h):
        alive = [x for x in bad if not (x & ~h)]
        if not alive:
            # Verify the reconstructed center directly against every survivor.
            _, center = min(
                (v[0], v[1])
                for x, v in data.items()
                if not (x & ~h) and all(norm(sub(P[i], v[1])) <= v[0] for i in indices(h))
            )
            assert all(norm(sub(P[i], center)) <= target for i in indices(h))
            return center
        w = Counter()
        for x in alive:
            w.update(data[x][2])
        W = [F(w[i]) / len(alive) for i in range(n)]
        assert sum(W) == 1
        var = sum(norm(x) * v for x, v in zip(P, W)) - norm(affine(P, W))
        assert var > target
        # Given A one can always take the complete set B of eligible partners.
        mass = {0: F()}
        best = (F(), 0, 0)
        for a in subsets(h):
            b = h
            for i in indices(a):
                b &= far[i]
            if not b:
                continue
            for x in a, b:
                if x not in mass:
                    mass[x] = sum(W[i] for i in indices(x))
            best = max(best, (min(mass[a], mass[b]), a, b))
        z, a, b = best
        assert z >= p and not (a & b), "no separated witness sets at this target"
        for side in (a, b):
            killed = sum(bool(x & side) for x in alive)
            assert killed >= mass[side] * len(alive)
        return a, b, None

    def admissible(u, v):
        # sqrt(u)-sqrt(v) <= sqrt(noise2), by two exact squarings.
        t = u - v - noise2
        return t <= 0 or t * t <= 4 * v * noise2

    def walk(h, actual, depth):
        cnt["visited"] += 1
        out = query(h)
        assert actual and not (actual & ~h)
        if len(out) == 2:
            assert all(norm(sub(P[i], out)) <= target for i in indices(actual))
            cnt["records"] += 1
            cnt["input-record pairs"] += actual.bit_count()
            cnt["max depth"] = max(cnt["max depth"], depth)
            return
        a, b, _ = out
        yes = no = 0
        for i in indices(actual):
            u = min(dist[i][j] for j in indices(a))
            v = min(dist[i][j] for j in indices(b))
            if admissible(u, v):
                no |= 1 << i
            if admissible(v, u):
                yes |= 1 << i
        assert yes | no == actual and yes & a == 0 and no & b == 0
        cnt["ambiguous"] += (yes & no).bit_count()
        for now, reject in ((yes, a), (no, b)):
            if now:
                walk(h & ~reject, now, depth + 1)

    walk((1 << n) - 1, (1 << n) - 1, 0)
    cnt["games"] += 1


def main():
    cnt = Counter()
    rng = Random(127820)
    pool = [
        (F(i, 5), F(j, 5)) for i in range(-5, 6) for j in range(-5, 6) if i * i + j * j <= 25
    ]
    game([(F(0), F(5, 6)), (F(7, 10), F(-2, 5)), (F(-7, 10), F(-2, 5))], F(4, 5), F(1, 2), cnt)
    for t2 in (F(1, 8), F(1, 4), F(1, 2)):
        for r in (F(1, 2), F(2, 3), F(4, 5)):
            for _ in range(12):
                game(rng.sample(pool, 8), r, t2, cnt)
    print(dict(cnt))
    assert cnt["triple only"] and cnt["ambiguous"] and cnt["max depth"] > 1
    print("noise ratio, fixed rate, adaptive upper rate, adaptive lower rate")
    for t in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.65, 0.7]:
        fixed = -0.5 * log(1 - 2 * t * t)
        lower = -0.5 * log(1 - t * t)
        upper = min(2 * t * t * log(2), fixed - lower)
        assert lower <= upper < fixed, "adaptive rate comparison fails"
        print(t, fixed, upper, lower)
    print("critical upper and lower", log(2), log(2) / 2)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    main()
