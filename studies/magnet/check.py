"""Exact finite polynomial checks and a separate transfer-matrix test, Python 3.12."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product


def canon(w):
    return min(s[i:] + s[:i] for s in (w, w[::-1]) for i in range(len(s)))


def histogram(w):
    n = len(w)
    return tuple(
        tuple(sorted((w * 2)[i : i + d].count("A") for i in range(n))) for d in range(1, n // 2 + 1)
    )


def first_collision():
    tested = 0
    pair = []
    for n in range(3, 13):
        baskets = defaultdict(list)
        for p in product("AB", repeat=n):
            w = "".join(p)
            tested += 1
            if canon(w) == w:
                baskets[histogram(w)].append(w)
        pair = [b for b in baskets.values() if len(b) > 1]
        print(n, "sites,", sum(len(b) for b in baskets.values()), "classes, collisions", pair)
        assert len(pair) == int(n == 12)
    assert len(pair[0]) == 2
    print("binary words tested", tested)
    return pair[0]


def enumerate_spins(w):
    # All spin assignments. z, d=1..6 and the pi/2 structure sum.
    out = [Counter() for _ in range(8)]
    for q in product((-1, 1), repeat=12):
        same = [a for j, a in enumerate(w) if q[j] == q[(j + 1) % 12]]
        key = (same.count("A"), same.count("B"), q.count(1))
        out[0][key] += 1
        for d in range(1, 7):
            out[d][key] += sum(a * q[(j + d) % 12] for j, a in enumerate(q))
        out[7][key] += (sum(q[0::4]) - sum(q[2::4])) ** 2 + (sum(q[1::4]) - sum(q[3::4])) ** 2
    return out


def mul(a, b):
    p = Counter()
    for (i, j, k), x in a.items():
        for (r, s, t), y in b.items():
            p[(i + r, j + s, k + t)] += x * y
    return p


def coeff(start, *factors):
    c = start.copy()
    for f in factors:
        c = mul(c, f)
    return c


def factor_test(u, v):
    U, V = enumerate_spins(u), enumerate_spins(v)
    d = []
    for a, b in zip(U, V):
        c = a.copy()
        c.subtract(b)
        d.append(c)
    assert all(not any(d[i].values()) for i in (0, 1))
    # (T-1)^2(T+1)^2 (X-Y)^3(X+Y)
    h = {(0, 0, 2): 1, (0, 0, 0): -1}
    q = {(1, 0, 0): 1, (0, 1, 0): -1}
    z = coeff(h, h, q, q, q, {(1, 0, 0): 1, (0, 1, 0): 1})
    p = coeff({(0, 0, 4): -4}, z, {(2, 2, 0): 1, (0, 0, 0): -1})
    q = coeff({(0, 0, 3): -8}, z, {(0, 0, 1): 1, (1, 1, 0): 1}, {(1, 1, 1): 1, (0, 0, 0): 1})
    m = {(0, 0, 1): 1, (0, 0, 0): -1}
    a = coeff({(1, 1, 2): 16}, z, m, m, {(1, 1, 2): 1, (0, 0, 1): 2, (1, 1, 0): 1})
    assert d[2] == p and d[3] == q and d[7] == a
    for b in d:
        zero = Counter()
        for (x, y, t), n in b.items():
            zero[x, y] += n
        assert not any(zero.values())
    print(
        "spin configurations",
        2**13,
        "nonzero coefficients of d=3",
        sum(v != 0 for v in d[3].values()),
    )
    return U, V


def value(c, x, y, t):
    return sum(n * x**i * y**j * t**h for (i, j, h), n in c.items())


I = (1, 0, 0, 1)
S = (1, 0, 0, -1)


def tr(a):
    return a[0] + a[3]


def times(A, B):
    a, b, c, d = A
    x, y, z, t = B
    return a * x + b * z, a * y + b * t, c * x + d * z, c * y + d * t


def transfer(w, x, y, t, d=None):
    A = I
    for j, k in enumerate(w):
        if j == 0 and d is not None or j == d:
            A = times(A, S)
        e = x if k == "A" else y
        A = times(A, (e * t, 1, t, e))
    return tr(A)


def corr(w, x, y, t, d):
    n = len(w)
    total = sum(transfer(w[j:] + w[:j], x, y, t, d) for j in range(n))
    return Q(total, n * transfer(w, x, y, t))


def repeats(u, v, U, V):
    for i in (2, 3):

        def windows(w, i=i):
            return Counter(min(d, d[::-1]) for d in [(w * 2)[j : j + i] for j in range(12)])

        assert windows(u) == windows(v)
    for x, y, t in [(Q(1, 2), Q(1, 100), 8), (2, 5, 3), (3, Q(1, 3), 2), (1, 3, 2), (4, 7, 1)]:
        z = transfer(u, x, y, t)
        assert z == transfer(v, x, y, t) == value(U[0], x, y, t)
        det = t**12 * (x * x - 1) ** 6 * (y * y - 1) ** 6
        for i in (2, 3):
            delta = value(U[i], x, y, t) - value(V[i], x, y, t)
            prev, f = 0, 1
            for r in range(1, 5):
                a = corr(u * r, x, y, t, i)
                b = corr(v * r, x, y, t, i)
                assert a - b == Q(delta * f, 12 * transfer(u * r, x, y, t))
                prev, f = f, z * f - det * prev
                if x == Q(1, 2) and i == 3:
                    assert a < 0 < b
                    print(f"periods {r}, C3 {float(a):+.11f} vs {float(b):+.11f}")
    print("one-cell d=2,3 and period-extension identities passed")


def expand(seed, block):
    return "".join(block + z for z in seed)


def families():
    words = ["AABABB"]
    for j in range(1, 6):
        words = [expand(w, a) for w in words for a in ("AB", "BA")]
        assert len(set(map(canon, words))) == 2**j
        for x, y, t in ((2, 5, 3), (3, 1, 7), (4, 7, 11)):
            assert len({transfer(w, x, y, t) for w in words}) == 1
        print("construction yields", len(words), "inequivalent cells of length", len(words[0]))


if __name__ == "__main__":
    assert __debug__
    u, v = first_collision()
    U, V = factor_test(u, v)
    repeats(u, v, U, V)
    families()
