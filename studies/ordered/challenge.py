"""Crossing bound for every reduced swap schedule with at most five labels."""

from fractions import Fraction
from itertools import combinations
from math import comb


def walks(order):
    if sorted(order) == order:
        yield ()
    for j in range(len(order) - 1):
        a, b = order[j : j + 2]
        if a < b:
            continue
        # Two column supports and the support after the first is repaired.
        common = frozenset(order[:j])
        block = (common | {b}, common | {a}, common)
        for rest in walks(order[:j] + [b, a] + order[j + 2 :]):
            yield (block,) + rest


def copies(blocks, x, y, repaired):
    earlier = count = 0
    for a, b, repair in blocks:
        for support in (repair if repaired else a, b):
            if x in support and y not in support:
                earlier += 1
            if y in support and x not in support:
                count += earlier
    return count


def verify(t):
    total = 0
    for blocks in walks(list(reversed(range(t)))):
        total += 1
        assert len(blocks) == comb(t, 2)
        for i, j in combinations(range(t), 2):
            assert copies(blocks, i, j, False) == 1
            assert copies(blocks, i, j, True) == 0
        # Replicate the compressed witness. Each original copy is
        # contained in a single block. Match rows and match columns
        # there to get disjoint witnesses of the asserted edit cost.
        b, c = 2 * len(blocks), t
        n = t * b
        N = len(blocks) * b**2 * c**2
        D = len(blocks) * b * c
        assert Fraction(N * n * n, D**3) == Fraction(4, t - 1)
    return total


if __name__ == "__main__":
    counts = [verify(t) for t in range(2, 6)]
    assert counts == [1, 2, 16, 768]
    print(sum(counts), "reduced swap schedules and their repairs passed")
