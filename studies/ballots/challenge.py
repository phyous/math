"""Independent tests for utility-only scores. Python 3.10+, exact integers."""

from fractions import Fraction
from itertools import combinations
from math import comb
from random import Random


def score(a, b):
    s, t = (a | b).bit_count(), (a & b).bit_count()
    return s * (9 * s + 16 * t), 9 * s + 8 * t or 1


def compositions(n, k):
    if k == 1:
        yield (n,)
    else:
        for i in range(n + 1):
            for tail in compositions(n - i, k - 1):
                yield (i,) + tail


def two():
    tested = bad = local = 0
    # Empty ballots add no constraints. Enumerate all multisets of ballots.
    for counts in compositions(15, 8):
        S = [0] * 3
        offset = 0
        for mask, count in enumerate(counts):
            part = ((1 << count) - 1) << offset
            offset += count
            for j in range(3):
                if mask >> j & 1:
                    S[j] |= part
        if not all(S):
            continue
        a, b, c = S
        if a.bit_count() < b.bit_count():
            a, b = b, a
        s, t = (a | b).bit_count(), (a & b).bit_count()
        d = b.bit_count()
        v = (c & a & ~b).bit_count()
        z = (c & ~(a | b)).bit_count()
        oldnum, oldden = score(a, b)
        newnum, newden = score(a, c)
        if 2 * d >= s:
            # Price s/2, the shared payers split the residual shortfalls.
            pay_a = s - 2 * (a & ~b).bit_count()
            pay_b = s - 2 * (b & ~a).bit_count()
            assert min(pay_a, pay_b) >= 0 and pay_a + pay_b == 2 * t
            violates = 16 * z > 9 * s
        else:
            # Price d. The entire smaller winner set spends, remaining
            # voters on A pay d/(s-d).
            violates = 8 * (z * (s - d) + v * (s - 2 * d)) > 9 * d * (s - d)
        if violates:
            assert newnum * oldden > oldnum * newden
            bad += 1
        elif all(u * oldden <= oldnum * w for u, w in [score(a, c), score(b, c)]):
            local += 1
        tested += 1
    assert local > 0 and bad > 0
    print("Three-candidate tests, bad payments, local maxima", tested, bad, local)


def hist(a, b):
    return len(a & b), len(a ^ b), 25 - len(a | b)


def witness():
    a = set(range(11))
    b = set(range(5, 16))
    c = set(range(16, 25))
    x, y = hist(a, b), hist(a, c)
    assert x == (6, 10, 9) and y == (0, 20, 5)
    assert hist(b, c) == y
    assert Fraction(len(c) * 2, len(a | b)) == Fraction(9, 8)
    A = set(range(16))
    B = set(range(16, 20))
    assert hist(A, B) == y
    S = {3, 7, 11, 12, 13, 14}
    groups = [{x ^ i for x in S} for i in A]
    assert all(sum(x in g for g in groups) == 6 for x in A)
    assert all(hist(A, g) == x and len(g) == 6 for g in groups)
    for d, e in combinations(groups, 2):
        assert len(d & e) == 2 and len(d | e) == 10
        assert Fraction(len(A) - len(d | e), len(d | e) // 2) > Fraction(9, 8)
    assert Fraction(6 * (len(A) - len(B)), len(groups) * len(B)) == Fraction(9, 8)
    assert Fraction(*score((1 << 16) - 1, ((1 << 4) - 1) << 16)) == 20
    assert Fraction(*score((1 << 11) - 1, ((1 << 11) - 1) << 5)) == 20
    print("Biplane intersections", comb(len(groups), 2), "scores", 20, 20)


def odd():
    checked = 0
    for l in range(1, 6):
        r = l + 1
        k = l + r
        alpha = Fraction(2 * r - 1, 2)
        d = 2 * l + 1
        D = l * r * d
        n = D + k * r + r * r + 5 * d + 10
        for t in range(1, r + 1):
            zeros, remainder = divmod(D + t, l)
            base = [r] * t + [0] * zeros
            if remainder:
                base.append(l - remainder)
            base += [l] * (n - len(base))
            assert sum(base) == n * l - D
            groups = []
            for h in range(d):
                group = [n - 1 - h] + list(
                    range(t + (t - 1) * h, t + (t - 1) * (h + 1))
                )
                assert all(base[i] == 0 for i in group[1:])
                assert base[group[0]] == l
                groups.append(group)
            assert len(set().union(*map(set, groups))) == d * t
            # A larger price than t/r cannot be charged to the leaders.
            p = Fraction(t, r)
            assert d * t - l * p > d * alpha * p
            assert sum(u == l for u in base) > (k + alpha) * r
            for j in range(1, r + 1):
                for chosen in combinations(range(d), j):
                    x = base.copy()
                    for i in range(t):
                        x[i] -= j
                    for index in chosen:
                        for i in groups[index]:
                            x[i] += 1
                    assert min(x) >= 0 and max(x) == r
                    assert sum(x) == n * l - D and x.count(r) == j
                    checked += 1
    print("Odd-seat utility transitions", checked)


def spokes():
    rng = Random(273)
    tested = 0
    for d in (1, 2, 7, 50):
        k = 140 * d
        for run in range(500):
            t = rng.randrange(9 * d + 1)
            x = [10 * d] * 6
            y = [10 * d] * 6
            paid_by_A = rng.randrange(t + 1)
            x[0] -= paid_by_A
            y[0] -= t - paid_by_A
            for z in (x, y):
                for _ in range(10 * d):
                    z[rng.randrange(6)] += 1
            j = min(range(1, 6), key=lambda i: x[i] + y[i])
            assert x[j] + y[j] <= 264 * d // 10

            def counts(x, y, t, h, i):
                return [sum(x) + h, sum(y) + h] + [
                    z[l] + (t if i == l else 0) for z in (x, y) for l in range(6)
                ]

            old = counts(x, y, t, 0, 0)
            for z in (x, y):
                z[0] += t
                z[j] -= 9 * d
            assert min(x + y) >= 0
            new = counts(x, y, 9 * d, 9 * d - t, j)
            assert sum(new) == 2 * k and old == new
            assert x[j] + y[j] + 9 * d < 18 * d
            tested += 1
    print("Bipartite transfers", tested)


if __name__ == "__main__":
    two()
    witness()
    odd()
    spokes()
