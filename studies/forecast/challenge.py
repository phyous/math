"""Independent time-by-size calculation and the four-unseen limit. Integer arithmetic."""

from collections import Counter
from fractions import Fraction
from itertools import product
from random import Random


def limit():
    law = Counter(
        tuple(word.count(i) for i in range(4)) for word in product(range(4), repeat=4)
    )
    common = sum(
        min(c, law[a + 1, b - 1, d + 1, e - 1]) for (a, b, d, e), c in law.items()
    )
    assert common == 76
    print("Limit of two-bin error bound", Fraction(common, 512))


def maximum_boundary(den, times):
    # Maximize both signs of the uniform discrepancy over monotone heights
    # on the integer time lattice. Heights in the Hall argument lie here.
    best = 0
    for orientation in (1, -1):
        row = [0] * (den + 1)
        for tau in times:
            acc = 0
            update = []
            for h, r in enumerate(row):
                acc = max(acc, r) if h else r
                update.append(acc + orientation * (den * (tau <= h) - h))
            row = update
        best = max(best, max(row))
    return best


def deficiency(edges, number):
    # Augmenting paths, no priority among the available slots.
    matching = [-1] * number

    def push(i, seen):
        for slot in edges[i]:
            if slot in seen:
                continue
            seen.add(slot)
            if matching[slot] < 0 or push(matching[slot], seen):
                matching[slot] = i
                return True
        return False

    return sum(not push(i, set()) for i in reversed(range(len(edges))))


def dyadic(x):
    return 1 << ((x - 1).bit_length())


def check(sample, stream, r):
    m = len(sample)
    ell = len(stream)
    loss = 0
    bound = 0
    for w in set(map(dyadic, sample + stream)):
        S = sorted([x for x in sample if dyadic(x) == w], reverse=True)
        U = [(x, t) for t, x in enumerate(stream, 1) if dyadic(x) == w]
        copies = [(x, b * m // r + 1) for b in range(r) for x in S[r - 1 :: r]]
        D = max(
            abs(m * sum(x >= u for x, _ in U) - ell * sum(x >= u for x in S))
            for u in set(S + [x for x, _ in U])
        )
        Z = maximum_boundary(ell, [t for _, t in sorted(U)])
        edges = [
            [j for j, (y, release) in enumerate(copies) if y >= x and t >= release]
            for x, t in U
        ]
        unused = set(range(len(copies)))
        spill = []
        for (x, t), neighbors in zip(U, edges, strict=True):
            choices = unused.intersection(neighbors)
            if choices:
                unused.remove(min(choices, key=lambda j: copies[j][0]))
            else:
                spill.append(x)
        assert len(spill) == deficiency(edges, len(copies))
        assert len(spill) * m * ell <= D * ell + Z * m + r * m * ell
        loss += sum(spill)
        bound += w * (D * ell + Z * m + r * m * ell)
    assert loss * m * ell <= bound
    return loss


if __name__ == "__main__":
    limit()
    rng = Random(492)
    hit = 0
    for rep in range(3000):
        m = rng.randrange(7, 90)
        stop = rng.randint(1, m)
        sizes = [rng.randint(1, 2 ** rng.randrange(1, 13)) for _ in range(m + stop)]
        r = rng.randint(1, 6)
        hit += check(sizes[:m], sizes[m:], r) > 0
    assert 0 < hit < 3000
    print("3000 truncated blocks checked,", hit, "spilling")
