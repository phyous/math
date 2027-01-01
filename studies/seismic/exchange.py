"""Exact finite-population AUCs for seven fixed marks and arbitrary order."""

from fractions import Fraction as F
from itertools import permutations, product
from math import factorial


def check():
    marks = tuple(range(7))
    total = factorial(len(marks))
    resets = frozenset((5, 6))
    r = len(resets)
    orders = []
    for perm in permutations(marks):
        data = {}
        last = 0
        cycle = 0
        for i, a in enumerate(perm):
            h = perm[last:i]
            age = len(h)
            value = sum((j + 1) * (m - 1) for j, m in enumerate(h))
            data[a] = (cycle, (age, -age, value, int(age == 0)))
            if a in resets:
                last = i + 1
                cycle += 1
        orders.append(data)

    for positives in (resets, {6}, {3, 4, 5, 6}, {1, 4, 6}, {0, 1}):
        pairs = list(product(positives, set(marks) - positives))
        within = 0
        raw = [0] * 4
        centered = [0] * 4
        for i, j in pairs:
            count = 0
            for data in orders:
                c, x = data[i]
                d, y = data[j]
                count += c == d
                for k, (a, b) in enumerate(zip(x, y, strict=True)):
                    sign = (a > b) - (a < b)
                    raw[k] += sign
                    if c != d:
                        centered[k] += sign
            outsiders = int(i not in resets) + int(j not in resets)
            assert F(count, total) == F(outsiders, r + outsiders)
            within += count
        assert centered == [0] * 4
        assert all(abs(x) <= within for x in raw)
        if positives == resets:
            assert raw[0] == within == -raw[1]
            assert F(within, len(pairs) * total) == F(1, r + 1)
        print(
            sorted(positives),
            "within",
            F(within, len(pairs) * total),
            "ordinary AUCs",
            *(F(1, 2) + F(x, 2 * total * len(pairs)) for x in raw),
            "all neutral AUCs",
            F(1, 2),
        )


if __name__ == "__main__":
    check()
