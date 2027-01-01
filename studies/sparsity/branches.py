"""Adversarial checks for the cubic induction, isotropic edge, and forest recurrence."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product


def cubic(n):
    rows = [0] * n

    def rec(i):
        if i == n:
            yield tuple(rows)
            return
        free = [j for j in range(i + 1, n) if rows[j].bit_count() < 3]
        for chosen in combinations(free, 3 - rows[i].bit_count()):
            for j in chosen:
                rows[i] |= 1 << j
                rows[j] |= 1 << i
            yield from rec(i + 1)
            for j in chosen:
                rows[i] ^= 1 << j
                rows[j] ^= 1 << i

    yield from rec(0)


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def two_color(rows):
    colors = {0: 0}
    queue = [0]
    bip = True
    while queue:
        i = queue.pop()
        for j in bits(rows[i]):
            if j not in colors:
                colors[j] = 1 - colors[i]
                queue.append(j)
            bip &= colors[j] != colors[i]
    return len(colors) == len(rows), bip


def creates_biclique(rows, extra):
    t = list(rows)
    for i, j in extra:
        assert i != j and not t[i] & (1 << j)
        t[i] |= 1 << j
        t[j] |= 1 << i
    # Three identical full neighborhoods are equivalent to K(3,3)
    # in a graph of maximum degree three.
    return any(row.bit_count() == 3 and t.count(row) == 3 for row in t)


def audit(rows, v, x, prime, cube, out):
    a, b = bits(rows[x] ^ (1 << v))
    y, z = bits(rows[v] ^ (1 << x))
    assert len({a, b, y, z}) == 4
    pairs = [[(a, y), (b, z)], [(b, y), (a, z)]]
    mask = (1 << x) | (1 << v)
    rem = [0 if mask >> i & 1 else row & ~mask for i, row in enumerate(rows)]

    def missing(edge):
        i, j = edge
        return not (rem[i] >> j & 1)

    singles = [e for p in pairs for e in p if missing(e)]
    clean = [e for e in singles if not creates_biclique(rem, [e])]
    assert clean, "CI needs a repairable missing edge"
    out["single"] += 1
    if len(clean) < len(singles):
        out["bad_single"] += 1
    if not prime and not cube:
        return
    match = [p for p in pairs if all(map(missing, p))]
    assert match, "cross matching exists"
    clean_m = [p for p in match if not creates_biclique(rem, p)]
    assert bool(clean_m) == (not cube), "cube is the matching obstruction"
    if cube:
        out["cube"] += 1
    elif len(match) > len(clean_m):
        out["repair"] += 1
    else:
        out["direct"] += 1


def branches():
    out = Counter()
    for n in (4, 6, 8):
        labeled = 0
        for rows in cubic(n):
            connected, bip = two_color(rows)
            if not connected:
                continue
            labeled += 1
            if creates_biclique(rows, []):
                continue
            twins = len(set(rows)) != len(rows)
            cube = n == 8 and bip  # cubic of order 4+4
            eligible = [(i, j) for i, row in enumerate(rows) for j in bits(row)
                        if i < j and not (row & rows[j])]
            assert bool(eligible) == (n > 4), "triangle-free edge choice"
            for v, x in eligible:
                audit(rows, v, x, not twins and not cube, cube, out)
        print("connected labeled cubic graphs", n, labeled)
    # Deleting 10,11 leaves K(3,3) minus one edge and K4 minus one.
    # A careless choice of a missing edge creates a K(3,3).
    edges = [(u, v) for u in range(3) for v in range(3, 6) if (u, v) != (0, 3)]
    edges += [e for e in combinations(range(6, 10), 2) if e != (6, 7)]
    edges += [(10, 11), (10, 0), (10, 6), (11, 3), (11, 7)]
    rows = [0] * 12
    for u, v in edges:
        rows[u] |= 1 << v
        rows[v] |= 1 << u
    assert all(row.bit_count() == 3 for row in rows)
    audit(rows, 10, 11, False, False, out)
    assert min(out[k] for k in ("repair", "cube", "bad_single")) > 0
    print("oriented by increasing label, plus the 12-vertex test", out)


def isotropic():
    for p in (2, 3, 5, 7):
        def dot(x, y):
            return sum(a * b for a, b in zip(x, y)) % p

        vectors = [x for x in product(range(p), repeat=4) if dot(x, x) == 0]
        pairs = sum(dot(x, y) == 0 for x in vectors for y in vectors)
        if p == 2:
            expected = 2 * p ** 3 + (p ** 3 - 2) * p ** 2
        else:
            # The split 4-space has (p+1)^2 isotropic lines.
            # Fix one such line. Its perpendicular quotient is split of
            # dimension two and the radical in the perpendicular has p points.
            expected = len(vectors) + (p + 1) ** 2 * (p - 1) * p * (2 * p - 1)
        assert pairs == expected, "isotropic edge count"
        print("isotropic perpendicular pairs", p, pairs)


@lru_cache(None)
def forest_steps(edges, d):
    if not edges:
        return frozenset([0])
    degree = Counter(v for e in edges for v in e)
    options = set()
    for i, pair in enumerate(edges):
        for u, v in (pair, pair[::-1]):
            if degree[v] != 1:
                continue
            for a in forest_steps(edges[:i] + edges[i + 1:], d):
                options.add(a + int(degree[u] == d - 1))
    return frozenset(options)


def forests():
    all_edges = list(combinations(range(6), 2))
    tested = 0
    for k in range(6):
        for edges in combinations(all_edges, k):
            degree = Counter(v for pair in edges for v in pair)
            delta = max(degree.values(), default=0)
            rank = forest_steps(edges, delta + 1)
            if not rank:  # a cycle remains
                continue
            tested += 1
            want = k if delta <= 1 else sum(i == delta for i in degree.values())
            assert rank == {want}, "forest divisor recurrence"
            assert forest_steps(edges, delta + 2) == {0}, "forest class stabilization"
    print("forests on six labels, all leaf orders", tested)


if __name__ == "__main__":
    isotropic()
    forests()
    branches()
