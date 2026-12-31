"""Exact tests for odd periodic chains, using polynomial division and short signed sums."""

from collections import defaultdict
from functools import cache
from itertools import chain, combinations_with_replacement
from math import gcd


def primes(n):
    result = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            result.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        result.append(n)
    return result


def phi(n):
    out = n
    for p in primes(n):
        out = out // p * (p - 1)
    return out


def threshold(n):
    P = max(primes(n))
    q = n // P
    if q == 1 or P == 3:
        return 6
    if q < P:
        return max(6, P)
    if P >= 7 and n % 3 == 0:
        return P + 1
    return P + 2


def divide(a, b):
    # ascending coefficients, monic divisor
    a = list(a)
    q = [0] * (len(a) - len(b) + 1)
    for j in reversed(range(len(q))):
        q[j] = a[j + len(b) - 1]
        for i, x in enumerate(b):
            a[j + i] -= q[j] * x
    return tuple(q), tuple(a[: len(b) - 1])


@cache
def cyclo(n):
    poly = (-1,) + (0,) * (n - 1) + (1,)
    for d in range(1, n):
        if n % d == 0:
            poly, remainder = divide(poly, cyclo(d))
            assert not any(remainder)
    return poly


def signatures(n, order):
    # Base big enough that a signed sum of at most 'order' reduced
    # vectors can vanish in the encoding only if every coefficient vanishes.
    poly = cyclo(n)
    assert len(poly) == phi(n) + 1
    rem = []
    for j in range(1, n // 2 + 1):
        a = [0] * n
        a[j] = 1
        a[n - j] = -1
        rem.append(divide(a, poly)[1])
    base = 2 * order * max(abs(x) for r in rem for x in r) + 3
    return [0] + [sum(x * base**i for i, x in enumerate(r)) for r in rem]


def rank(rows):
    basis = {}
    for w in rows:
        v = list(w)
        for i in range(len(v)):
            x = v[i]
            if not x:
                continue
            if i not in basis:
                basis[i] = v
                break
            b = basis[i]
            for j in range(i, len(v)):
                v[j] = b[i] * v[j] - x * b[j]
            g = gcd(*v)
            if g > 1:
                v = [y // g for y in v]
    return len(basis)


def low_model(n):
    # Unfolded momenta, independent check against Comito et al. Table 1.
    s = signatures(n, 5)
    vals = [s[(n - k) // 2 if k % 2 else k // 2] for k in range(n)]
    memo = defaultdict(list)
    for i in (1, 2):
        for pair in combinations_with_replacement(range(1, n), i):
            memo[sum(vals[j] for j in pair), sum(pair) % n].append(pair)
    rows = []
    for i in (2, 3, 4):
        for rhs in combinations_with_replacement(range(1, n), i):
            key = sum(vals[j] for j in rhs), sum(rhs) % n
            for lhs in memo.get(key, ()):
                if len(lhs) + len(rhs) > 5:
                    continue
                row = tuple(lhs.count(j) - rhs.count(j) for j in range(1, n))
                if any(row):
                    rows.append(row)
    return n - 1 - rank(rows)


def can_orient(n, word):
    # Each folded index contributes either momentum sign, independently.
    residues = {0}
    for j in word:
        residues = {(x + t) % n for x in residues for t in (j, -j)}
    return 0 in residues


def projected_relations(n, K):
    # Enumerate all folded frequency rows of length <=K by joining
    # disjoint halves of a canonically sorted and zero-padded multiset.
    signs = signatures(n, K)
    space = [0, *chain.from_iterable((i, -i) for i in range(1, n // 2 + 1))]
    values = [0, *chain.from_iterable((s, -s) for s in signs[1:])]
    half = K // 2
    d = defaultdict(list)
    for t in combinations_with_replacement(range(n), half):
        d[sum(values[i] for i in t)].append(t)
    rows = set()
    for u in combinations_with_replacement(range(n), K - half):
        for t in d.get(-sum(values[i] for i in u), ()):
            if t[-1] > u[0]:
                continue
            seq = [space[x] for x in t + u if x]
            if not seq or seq[0] < 0:
                continue
            if any(-i in seq for i in seq):
                continue
            if len(seq) >= K - 1 and not can_orient(n, seq):
                continue
            rows.add(tuple(seq.count(i) - seq.count(-i) for i in range(1, n // 2 + 1)))
    return rows


def p_cycle(n, p, r):
    return [r + t * (n // p) for t in range(p)]


def construction(n):
    P = max(primes(n))
    q = n // P
    T = threshold(n)
    signs = signatures(n, T)
    rows = []
    for p in primes(n):
        for r in range(1, (n // p + 1) // 2):
            js = p_cycle(n, p, r)
            if p + 2 <= T:
                rem = sum(js) * pow(2, -1, n) % n
                if rem:
                    js.extend([rem, n - rem])
            elif p == P and p >= 7 and q >= P and n % 3 == 0:
                js = [-(r + n // 3), -(r - n // 3), *js[1:]]
            assert len(js) <= T and can_orient(n, js)
            js = [j % n for j in js]
            assert all(js)
            row = tuple(js.count(j) - js.count(n - j) for j in range(1, n // 2 + 1))
            assert sum(x * y for x, y in zip(row, signs[1:])) == 0
            rows.append(row)
    assert rank(rows) == (n - 1 - phi(n)) // 2


if __name__ == "__main__":
    assert __debug__
    for n, expected in [(9, 3), (15, 5), (21, 9), (27, 9)]:
        result = low_model(n)
        assert result == expected
        print(f"N={n}, J5={result}, source value={expected}, all-order={phi(n) // 2}")
    for n in range(3, 102, 2):
        construction(n)
    print("All upper constructions at odd N from 3 to 101 passed.")
    for n in (21, 25, 35, 45, 49, 63):
        t = threshold(n)
        rows = projected_relations(n, t - 1)
        j = (n - 1) // 2 - rank(rows)
        print(f"N={n} order {t - 1} leaves {j}, order {t} leaves {phi(n) // 2}", flush=True)
        assert j > phi(n) // 2
