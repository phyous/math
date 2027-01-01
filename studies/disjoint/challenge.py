"""Independent extraction and terminal stress tests, no data or dependencies."""

from itertools import combinations, combinations_with_replacement, product
from math import comb, prod
from random import Random


def extraction():
    # All ordered menus for three sources and three relays in two-edge layers.
    # Deliveries and relays by complete enumeration, no grouping heuristic.
    nodes = range(3)
    menus = [c for i in range(1, 4) for c in combinations(nodes, i)]
    cases = sharp = 0
    for M in product(menus, repeat=3):
        b = min(map(len, M))
        for u in product(range(3), repeat=3):
            possible = set()
            for rows in product(
                *(list(combinations_with_replacement(a, r)) for a, r in zip(M, u))
            ):
                v = sum(rows, ())
                possible.add(tuple(v.count(i) for i in nodes))
            for singles in product(range(2), repeat=3):
                # Each parity pattern needs only the parity of total relay pairs.
                gain = max(
                    sum((s + a) // 2 for s, a in zip(singles, x)) for x in possible
                )
                for odd, extra in product(range(2), repeat=2):
                    got = (gain + extra + odd) // 2
                    required = (
                        2 * b * extra
                        + b * sum(u)
                        - 2 * b * (1 - odd)
                        - (3 - sum(singles))
                    )
                    assert 4 * b * got >= required
                    cases += 1
                    sharp += 4 * b * got == required and required > 0
    print("two layers", cases, "positive tight", sharp)


def terminals():
    # Compare the one-swap inequality to exact enumeration via block products.
    rng = Random(39162)
    checked = 0
    for L in (1, 2, 3, 4, 7):
        for k in (59, 103, 137, 203, 357, 503):
            for s in (1, 2, 5, 13):
                N = 2 * k + s
                c = 2 * ((k // (3 * L)) * 3 * L)
                blocks = [range(i, i + 3 * L) for i in range(0, c, 3 * L)] + [
                    range(i, i + 1) for i in range(c, N)
                ]
                for j in range(25):
                    v = set(rng.sample(range(N), k))
                    cap = [len(set(b) - v) for b in blocks]
                    assert sum(cap) == k + s
                    for h in (1, 2, 5, 7, k // 3, k // 2, k // 2 + s):
                        # Maximize success by discrete concavity, varying block counts.
                        # Ordered ratios manually selected by exact integer arithmetic.
                        from fractions import Fraction as F

                        if h == 1:
                            fractions = sorted(
                                (F(a - i, i + 1) for a in cap for i in range(a)),
                                reverse=True,
                            )
                        num = prod(fractions[:h])
                        assert num.denominator == 1
                        assert (
                            num * h * (k + s - h - 3 * L)
                            <= comb(k + s, h) * (3 * L) ** 2
                        )
                        checked += 1
    print("maximum compatible counts", checked)


if __name__ == "__main__":
    extraction()
    terminals()
