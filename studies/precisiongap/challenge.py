"""Exact signs via Pauli multiplication on integer bit masks."""

from itertools import product, combinations


def times(a, b):
    x, z, sign = a
    u, v, s = b
    return (x ^ u, z ^ v, sign * s * (-1) ** (z & u).bit_count())


def anti(a, b):
    return times(a, b)[2] != times(b, a)[2]


def edge(a, b):
    return next(((x - y) % 5 in (1, 4) for x, y in zip(a, b) if x != y), False)


for m in range(1, 4):
    words = list(product(range(5), repeat=m))
    ops = [
        (1 << i, sum(1 << j for j, other in enumerate(words[:i]) if edge(w, other)), 1)
        for i, w in enumerate(words)
    ]
    assert all(times(a, a) == (0, 0, 1) for a in ops)
    for i, j in combinations(range(len(words)), 2):
        assert anti(ops[i], ops[j]) == edge(words[i], words[j])
    for suffix in product(range(5), repeat=m - 1):
        g = [ops[words.index((i,) + suffix)] for i in range(5)]
        pairs = [times(g[i], g[(i + 2) % 5]) for i in range(5)]
        assert all(times(x, x) == (0, 0, 1) for x in pairs)
        assert all(anti(a, b) for a, b in combinations(pairs, 2))
    commuting = [ops[words.index(w)] for w in product((0, 2), repeat=m)]
    assert len(commuting) == 2**m
    assert not any(anti(a, b) for a, b in combinations(commuting, 2))
    ncomm = sum(not anti(a, b) for a, b in combinations(ops, 2))
    assert 4 * ncomm == len(words) * (len(words) - 1)
    print("Pauli strings", len(words), "commuting pairs", ncomm, "commuting subset", len(commuting))
