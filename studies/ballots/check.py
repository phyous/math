"""Constructive replay of the Pareto argument, including repeated support sets."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement
from random import Random

counts = Counter()


def bits(v):
    while v:
        b = v & -v
        yield b.bit_length() - 1
        v -= b


def examine(sets):
    # Sort so that candidate 0 has the most votes. Bitsets are voter sets.
    S = sorted(sets, key=int.bit_count, reverse=True)
    M = S[0].bit_count()
    A = S[0]
    K = list(range(len(S)))
    n = max(S).bit_length()
    pairs = list(combinations(K, 2))

    def check(W, p, by):
        assert p > 0 and sorted(by) == sorted(W)
        total = [Q(0)] * n
        for c, charges in by.items():
            assert sum(charges.values()) == p
            for i, money in charges.items():
                assert money >= 0 and S[c] & (1 << i)
                total[i] += money
        assert max(total) <= 1
        for c in K:
            if c not in W:
                assert sum(1 - total[i] for i in bits(S[c])) <= p
        counts["certificates"] += 1
        return W, p, by

    def pay(W):
        a, b = W
        if S[a].bit_count() > S[b].bit_count():
            a, b = b, a
        X, Y = S[a], S[b]
        p = min(Q(X.bit_count()), Q((X | Y).bit_count(), 2))
        # Fund the smaller set from its exclusive voters first.
        left = p
        by = {a: {}, b: {}}
        for group in (X & ~Y, X & Y):
            for i in bits(group):
                by[a][i] = min(1, left)
                left -= by[a][i]
        assert left == 0
        left = p
        for i in bits(Y):
            by[b][i] = min(left, 1 - by[a].get(i, 0))
            left -= by[b][i]
        assert left == 0
        if p * 2 == (X | Y).bit_count():
            counts["union"] += 1
        else:
            counts["one exhausted"] += 1
        return check(W, p, by)

    def improves(V, W):
        # Comparing both levels gives exactly coordinatewise dominance.
        a, b = map(S.__getitem__, V)
        c, d = map(S.__getitem__, W)
        return not ((c | d) & ~(a | b) or (c & d) & ~(a & b)) and (
            (c | d) != (a | b) or (c & d) != (a & b)
        )

    s, e = max((Q(M * S[d].bit_count(), M + (A & S[d]).bit_count()), d) for d in K[1:])
    W, p, by = check(
        (0, e),
        s,
        {
            0: {i: s / M for i in bits(A)},
            e: {i: 1 - s / M * int(bool(A & (1 << i))) for i in bits(S[e])},
        },
    )
    # Construct an adequate companion without solving a linear program.
    # If (5) fails, the most popular qualifying d yields a certificate
    # by uniform spending outside D, or by exhausting the union.
    while True:
        b = W[1]
        B = S[b]
        m = B.bit_count()
        bad = [
            i
            for i in K[1:]
            if S[i].bit_count() > m and (S[i] & ~A).bit_count() > 2 * m - M
        ]
        supersets = [i for i in K[1:] if S[i] != B and B & ~S[i] == 0]
        if bad:
            d = bad[0]
            D = S[d]
            q = Q(D.bit_count())
            if 2 * q < (D | A).bit_count():
                W, p, by = check(
                    (0, d),
                    q,
                    {
                        0: {i: q / (A & ~D).bit_count() for i in bits(A & ~D)},
                        d: {i: 1 for i in bits(D)},
                    },
                )
            else:
                W, p, by = pay((0, d))
            counts["increase"] += 1
        elif supersets:
            d = supersets[0]
            W, p, by = check((0, d), p, {0: by[0], d: by[b]})
            counts["superset"] += 1
        else:
            break
        assert S[W[1]].bit_count() > m
    better = [V for V in pairs if improves(V, W)]
    available = [W]
    for V in better:
        assert set(V).isdisjoint(W)
        assert all(S[i].bit_count() > m for i in V)
        pay(V)
        counts["disjoint dominance"] += 1
        available.append(V)
    assert any(not any(improves(V, U) for V in pairs) for U in available)
    counts["profiles"] += 1


if __name__ == "__main__":
    # Include the headline as well as the separate Pareto checks below.
    from pathlib import Path
    from runpy import run_path
    run_path(str(Path(__file__).with_name("challenge.py")))["headline"]()
    for sets in combinations_with_replacement(range(1, 16), 5):
        examine(sets)
    assert counts["profiles"] == 11628
    rng = Random(3701)
    for _ in range(2500):
        n = rng.randint(4, 15)
        examine([rng.randrange(1, 1 << n) for _ in range(rng.randint(3, 12))])

    # A strict disjoint Pareto improvement with unequal support sizes.
    def group(*ranges):
        return sum(1 << i for start, stop in ranges for i in range(start, stop))

    examine(
        [
            group((0, 10)),
            group((10, 18)),
            group((0, 5), (10, 14)),
            group((5, 10), (14, 19)),
        ]
    )
    assert (
        min(
            counts[x]
            for x in ("one exhausted", "union", "disjoint dominance", "increase")
        )
        > 0
    )
    print(dict(counts))
