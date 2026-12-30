"""Exact diffraction, constructive inversion, and a separate smoothed illustration."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import exp, fsum, isqrt, log
from random import Random


def restrict(m, lo=0, hi=10**9):
    return {x: a for x, a in m.items() if a and lo <= x <= hi}


def mix(*terms):
    t = Counter()
    for c, m in terms:
        for x, a in m.items():
            t[x] += a * c
    return restrict(t)


def spread(m, w):
    t = Counter()
    for j, b in w.items():
        for x, a in m.items():
            t[j * x] += b * a
    return restrict(t)


def brute(n, cross):
    # u²+uv+v² >= (u²+v²)/2
    b = isqrt(2 * n)
    t = Counter(
        u * u + cross * u * v + v * v for u, v in product(range(-b, b + 1), repeat=2)
    )
    divisor = 6 if cross else 4
    assert all(a % divisor == 0 for x, a in t.items() if x > 0 and x <= n)
    return {x: a // divisor for x, a in t.items() if x > 0 and x <= n}


SQUARE, HEX = (brute(6, c) for c in (0, 1))


def scan(a, b, bound):
    return restrict(mix((1, spread(a, SQUARE)), (1, spread(b, HEX))), hi=bound)


def cutoff(r):
    assert 1 <= r < F(5, 2)
    return r * (
        2
        if r < 2
        else F(9, 4)
        if r < F(9, 4)
        else F(200, 81)
        if r < F(200, 81)
        else F(5, 2)
    )


def solve(y, r):
    m = cutoff(r)
    z = restrict(spread(y, {1: 1, 2: -1, 5: -2}), hi=m)
    if r < 2:
        e = restrict(spread(z, {F(1, 2): -1}), 1, r)
        b = restrict(spread(e, {1: 1, F(3, 2): 1}), 1, r)
    else:
        # use open lower endpoint in each high band
        high = lambda t, u: {x: a for x, a in t.items() if x > u}
        h = restrict(
            spread(high(z, r), {F(1, 2): -1, F(3, 4): -1, 1: -1, F(9, 8): -1}), 1, r
        )
        tail = high(
            restrict(
                mix((1, z), (-1, spread(h, {1: 1, 2: -1, 3: 1, 4: 1, 5: -2, 6: -1}))), hi=m
            ),
            2 * r,
        )
        a0 = 4 * r / 9
        # Tail divided by 5. Read its bottom strip twice to infer the missing top.
        a = m / 5
        j = spread(tail, {F(1, 5): 1})
        missed = restrict(
            high(mix((1, spread(j, {F(10, 9): 1})), (2, spread(j, {F(100, 81): 1}))), a),
            1,
            r / 2,
        )
        seed = mix((1, missed), (-F(1, 2), j))
        c = {}
        term = seed
        for _ in range(10):
            c = mix((1, c), (1, term))
            temp = mix(
                (1, spread(high(term, a0), {F(9, 10): 1})), (1, spread(term, {F(6, 5): 1}))
            )
            term = restrict(mix((F(1, 2), temp)), hi=a)
            if not term:
                break
        assert not term
        b = restrict(
            mix((1, h), (1, spread(c, {1: 1, F(3, 2): 1, 2: 1, F(9, 4): 1}))), 1, r
        )
    a = restrict(mix((1, z), (-1, b), (1, spread(b, {2: 1}))), 1, r)
    return a, b


def collision(r):
    if r < 2:
        return {r: 1}, {r: 1}
    c = {r / 2: 1} if r < F(9, 4) else {4 * r / 9: 1, 40 * r / 81: 2}
    if r >= F(200, 81):
        c = {
            r * t / 20000: w
            for t, w in [(10000, 16), (9000, 8), (8100, 4), (9720, 2), (8748, 1)]
        }
    b = restrict(spread(c, {1: 1, F(3, 2): 1, 2: 1, F(9, 4): 1}), 1, r)
    return mix((1, b), (-1, spread(c, {2: 1}))), b


def check():
    rng = Random(154991)
    widths = sorted(
        set(
            [
                F(1),
                F(199999, 100000),
                F(2),
                F(22499, 10000),
                F(9, 4),
                F(242999, 100000),
                F(200, 81),
                F(200, 81) - F(1, 10**5),
                F(249999, 100000),
            ]
            + [F(i, 100) for i in range(100, 250)]
        )
    )
    for r in widths:
        m = cutoff(r)
        a, b = collision(r)
        assert a and b and min(*a.values(), *b.values()) > 0
        diff = mix((1, scan(a, {}, m)), (-1, scan({}, b, m)))
        assert list(diff) == [m], (r, a, b, diff)
        for _ in range(5):

            def signed(r=r):
                val = {
                    1,
                    r,
                    r / 2,
                    4 * r / 9,
                    40 * r / 81,
                    2 * r / 3,
                    F(3, 2),
                    F(10, 9),
                    F(9, 4),
                    F(2),
                }
                val.update(1 + (r - 1) * F(rng.randrange(105), 104) for j in range(12))
                return restrict({F(x): rng.randint(-9, 9) for x in val}, 1, r)

            a, b = signed(), signed()
            got = solve(scan(a, b, m), r)
            assert got == (a, b), (r, got, a, b)
    print(len(widths), "sharp aliases and", 5 * len(widths), "exact signed recoveries")
    a, b = collision(F(9, 4))
    print("Square", a, "triangular", b)


def illustration():
    # Direct geometric ring data, followed by ordinary triangular substitution.
    # Dirichlet character computation is independent of both.
    N = 50000
    s, h = (brute(N, c) for c in (0, 1))
    v = [h.get(i, 0) for i in range(N + 1)]
    w = [(0, 1, -1)[i % 3] for i in range(N + 1)]
    for i in range(1, N + 1):
        for j in range(2, N // i + 1):
            v[i * j] -= v[i] * s.get(j, 0)
            w[i * j] -= w[i] * (0, 1, 0, -1)[j % 4]
    assert v == w
    print("First", N, "false square coefficients from two methods:", w[1:14])
    for X in [10, 20, 40, 80, 160, 320, 640, 1280, 2560, 5120, 10240]:
        # For n>N, exp(-log(n/X)^2/(2d²)) <= (n/X)^(-70).
        # |w(n)| <= n, so integral comparison gives the tail below.
        assert log(N / X) > 140 * 0.08**2
        tail = X**70 / (68 * N**68)
        assert tail < 1e-36
        g = fsum(a * exp(-0.5 * (log(n / X) / 0.08) ** 2) for n, a in enumerate(w) if a)
        print(f"X={X:5d} G={g:+.8f}")


if __name__ == "__main__":
    check()
    illustration()
