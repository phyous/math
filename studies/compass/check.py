"""Direct, exact angular sums for binary forms, with no ideal arithmetic."""

from collections import Counter
from math import gcd, isqrt


def forms(d):
    for a in range(1, isqrt(d // 3) + 1):
        for b in range(-a + 1, a + 1):
            c, u = divmod(b * b + d, 4 * a)
            if u == 0 and c >= a and (a < c or b >= 0) and gcd(a, b, c) == 1:
                yield a, b, c


def w_of(d):
    if isqrt(d) ** 2 == d:
        return 4
    if d % 3 == 0 and 3 * isqrt(d // 3) ** 2 == d:
        return 6
    return 2


def mul(z, t, d):
    a, b = z
    c, e = t
    return a * c - d * b * e, a * e + b * c


def records(q, stop, levels=5):
    a, b, c = q
    d = 4 * a * c - b * b
    w = w_of(d)
    # 4aQ=(2ax+by)^2 + d y². Keep one of each antipodal pair.
    tab = {}
    for y in range(isqrt(4 * a * stop // d) + 1):
        r = isqrt(4 * a * stop - d * y * y)
        for x in range(1 if y == 0 else -((r + b * y) // (2 * a)), (r - b * y) // (2 * a) + 1):
            k = a * x * x + b * x * y + c * y * y
            assert 1 <= k <= stop
            key = (2 * a * x + b * y, y)
            base = (1, 0)
            for _ in range(w):
                base = mul(base, key, d)
            z = (1, 0)
            row = tab.setdefault(k, [0] * (2 * levels + 3))
            row[0] += 2
            for j in range(1, levels + 1):
                z = mul(base, z, d)
                row[2 * j - 1] += 2 * z[0]
                row[2 * j] += 2 * z[1]
            # also record the lower second harmonic as a negative control
            u, v = mul(key, key, d)
            row[-2] += 2 * u
            row[-1] += 2 * v
    for n, row in tab.items():
        for j in range(1, levels + 1):
            assert row[2 * j - 1] or row[2 * j], (q, n, j * w)
    return tab


def primes(stop):
    return [n for n in range(2, stop + 1) if all(n % i for i in range(2, isqrt(n) + 1))]


def split(q, n, goal=2):
    # Explicit vector count in a larger rectangle, no symmetry reduction.
    a, b, c = q
    d = 4 * a * c - b * b
    z = (0, 0)
    for x in range(-isqrt(4 * c * n // d), isqrt(4 * c * n // d) + 1):
        for y in range(-isqrt(4 * a * n // d), isqrt(4 * a * n // d) + 1):
            if a * x * x + b * x * y + c * y * y == n:
                u = (1, 0)
                for _ in range(goal):
                    u = mul(u, (2 * a * x + b * y, y), d)
                z = (z[0] + u[0], z[1] + u[1])
    return z


def audit():
    counts = Counter()
    for d in range(3, 241):
        for q in forms(d):
            t = records(q, 1500)
            counts["forms"] += 1
            counts["occupied"] += len(t)
            counts["harmonics"] += 5 * len(t)
            counts["second zero"] += sum(m[-2:] == [0, 0] for m in t.values())
            if w_of(d) == 2:
                assert all(m[-2:] != [0, 0] for m in t.values())
            k = next(iter(sorted(t, reverse=True)))
            # One large shell per form, in a different enumeration.
            assert split(q, k, w_of(d)) == tuple(t[k][1:3])
    print(counts)
    # Class number three, 2G=G. The two nonprincipal classes have the same values.
    d = 23
    forms23 = list(forms(d))
    assert forms23 == [(1, 1, 6), (2, -1, 3), (2, 1, 3)]
    N, P = 800, 239
    tables = [records(q, N * P, 2) for q in forms23]

    def pop(n):
        return {i for i, t in enumerate(tables) if n in t}

    checks = 0
    fills = 0
    for p in primes(P):
        if d == p or len(pop(p)) != 2:
            continue
        # This prime has a nonprincipal class. Each occupied class j contributes to j±1.
        for m in range(1, N + 1):
            if m % p == 0:
                continue
            old = pop(m)
            nxt = pop(m * p)
            assert nxt == {(x + a) % 3 for x in old for a in (-1, 1)}
            checks += 1
            if len(old) == 2:
                assert len(nxt) == 3
                fills += 1
    print(checks, "support comparisons,", fills, "fills in discriminant -23")
    assert len(pop(2)) == len(pop(3)) == 2 and len(pop(6)) == 3 and len(pop(2 * 2)) == 3
    # Repeated prime products can count the same ideal twice even when support agrees.
    assert tables[0][4][0] + tables[1][4][0] + tables[2][4][0] == 6
    print("Repeated 2: 3 ideals of norm 4, versus 4 products with multiplicity")
    print("Principal form, n=6. Exact unnormalized moment:", tables[0][6][1:3])


if __name__ == "__main__":
    audit()
