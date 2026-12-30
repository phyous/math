"""Exact matrix replay of pair omissions and matching omissions.
Each coefficient occupies its own field of an integer. No rounding occurs
because coefficients start with more factors of two than there are operations.
"""

import functools
import operator
from itertools import combinations


def initial(n, m):
    shift = m + 2
    return tuple(1 << (j * shift + m) for j in range(n))


def update(a, edge):
    i, j = edge
    mean = (a[i] + a[j]) >> 1
    out = list(a)
    out[i] = out[j] = mean
    return tuple(out)


def product(n, word):
    x = initial(n, len(word))
    for edge in word:
        x = update(x, edge)
    return x


def works(n, word):
    # Exact consensus on every initial vector, because the packed rows agree
    # and column sums are preserved.
    return len(set(product(n, word))) == 1


def split(n, word):
    used = []
    rest = []
    x = initial(n, len(word))
    for edge in word:
        nxt = update(x, edge)
        (used if x != nxt else rest).append(edge)
        x = nxt
    return used, rest


def failures(n, word):
    return [i for i in range(len(word)) if not works(n, word[:i] + word[i + 1 :])]


def exhaustive():
    n = 4
    calls = list(combinations(range(n), 2))
    counts = [[0, 0, 0] for _ in range(9)]

    def walk(rows, word):
        row = counts[len(word)]
        row[0] += 1
        if len(set(rows)) == 1:
            row[1] += 1
            # Test each omitted operation.
            if all(works(n, word[:i] + word[i + 1 :]) for i in range(len(word))):
                row[2] += 1
                first, remain = split(n, word)
                assert works(n, first) and works(n, remain)
        if len(word) < 8:
            for call in calls:
                walk(update(rows, call), word + (call,))

    walk(initial(n, 8), ())
    assert next(i for i, row in enumerate(counts) if row[1]) == 4
    assert next(i for i, row in enumerate(counts) if row[2]) == 8
    print("All four-node words to depth eight.", sum(x[0] for x in counts), "tested.")
    print("Length, schedules, exact schedules, survive one lost pair")
    for i, row in enumerate(counts):
        print(i, *row)


def rounds(n, vectors):
    return [[(j, j ^ v) for j in range(n) if j < (j ^ v)] for v in vectors]


def matching_check(n, vectors, f):
    steps = rounds(n, vectors)
    count = 0
    for k in range(f + 1):
        for miss in combinations(range(len(steps)), k):
            assert works(n, [e for i, s in enumerate(steps) if i not in miss for e in s])
            count += 1
    print("Whole-round patterns checked", n, vectors, count)
    return functools.reduce(operator.iadd, steps, [])


def more():
    for k in (2, 3, 4, 6):
        n = 2**k
        word = matching_check(n, [2**j for j in range(k)] + [n - 1], 1)
        bad = failures(n, word)
        assert bad
        print("Single-pair counterexamples in this schedule", len(bad), "of", len(word))
    matching_check(8, [1, 2, 3, 4, 5, 6], 2)
    best = functools.reduce(operator.iadd, rounds(8, [1, 2, 4]), [])
    triple = best * 3
    for k in range(3):
        for miss in combinations(range(len(triple)), k):
            assert works(8, [e for i, e in enumerate(triple) if i not in miss])
    for _ in range(3):
        used, triple = split(8, triple)
        assert len(used) == 12 and works(8, used)
    assert not triple
    # Tolerating a skipped block does not require tolerating a missing
    # operation from a partially completed block.
    unit = rounds(4, [1, 2, 3])
    assert all(
        works(4, functools.reduce(operator.iadd, unit[:i] + unit[i + 1 :], [])) for i in range(3)
    )
    assert failures(4, functools.reduce(operator.iadd, unit, []))


if __name__ == "__main__":
    exhaustive()
    more()
