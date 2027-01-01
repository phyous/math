"""Exact dimension tests and finite point counts. Python 3.10+."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import prod, factorial


def planes(m, r, p):
    """Reduced row bases of r-planes in the m-coordinate space."""
    for piv in combinations(range(m), r):
        rows = [[int(j == i) for j in range(m)] for i in piv]
        free = [(i, j) for i, a in enumerate(piv)
                for j in range(a + 1, m) if j not in piv]
        for values in product(range(p), repeat=len(free)):
            for (i, j), z in zip(free, values):
                rows[i][j] = z
            yield rows


def directions(rows, p):
    out = []
    for col in zip(*rows):
        first = next((i for i in col if i), 0)
        if first:
            out.append(tuple(x * pow(first, -1, p) % p for x in col))
    return out


def weight_profile(m, rows, p):
    """Number of vectors in this plane supported on each coordinate set."""
    counts = [0] * (1 << m)
    counts[0] = 1
    vectors = [(0,) * m]
    for row in rows:
        new = []
        for x in vectors:
            for k in range(1, p):
                y = tuple((a + k * b) % p for a, b in zip(x, row))
                mask = sum(1 << i for i, c in enumerate(y) if c)
                counts[mask] += 1
                new.append(y)
        vectors.extend(new)
    for j in range(m):
        bit = 1 << j
        for w in range(1 << m):
            if w & bit:
                counts[w] += counts[w ^ bit]
    return counts


def row_ranks4():
    """All geometric incidence types for m=4.
    r=1 uses the support, r=3 the dual support, and r=2 the parallel
    classes of nonzero coordinate forms. Four distinct directions exist
    on the projective line over F3. These cover every algebraic closure.
    Multiplicities of patterns over F3 are irrelevant.
    """
    logs = {3 ** i: i for i in range(5)}
    census = []
    for r in range(1, 5):
        strata = {}
        for rows in planes(4, r, 3):
            lens = tuple(logs[x] for x in weight_profile(4, rows, 3))
            nonzero = directions(rows, 3)
            if r == 1:
                dim = len(nonzero) - 1
            elif r == 2:
                dim = len(nonzero) + len(set(nonzero)) - 4
            elif r == 3:
                dim = sum(lens[1 << i] == 0 for i in range(4)) - 1
            else:
                dim = 0
            assert strata.setdefault(lens, dim) == dim
        census.extend((r, a, b) for a, b in strata.items())
    return census


def recognition():
    profiles = row_ranks4()
    outcomes = Counter()
    for cols in combinations_with_replacement(range(16), 4):
        rows = [sum(1 << j for j, x in enumerate(cols) if x >> i & 1)
                for i in range(4)]
        delta = max(a.bit_count() for a in [*cols, *rows])
        twins = any((a & b).bit_count() >= 3
                    for side in (cols, rows) for a, b in combinations(side, 2))
        cube = all(a.bit_count() == 3 for a in [*cols, *rows])
        complete = any((a & b & c).bit_count() >= 3
                       for a, b, c in combinations(cols, 3))
        # Formula (6) with m=d=4. The t=0 term is strictly negative
        # after subtracting dr for every r>=1.
        gap = max(dim + sum(lens[col] for col in cols) - 4 * r
                  for r, lens, dim in profiles)
        accepts = delta <= 3 and not twins and not cube
        assert accepts == (gap < 0), "dimension-four prime obstruction"
        if delta <= 3:
            assert (gap <= 0) == (not complete), "subcubic complete intersection"
        weight = factorial(4) // prod(factorial(t) for t in Counter(cols).values())
        outcomes[accepts, gap <= 0] += weight
    assert sum(outcomes.values()) == 65536
    print("4 by 4 support patterns", len(profiles), "masks by (prime, CI)", outcomes)


def partitions(m):
    """Zero is always available. Other classes use discovery order."""
    a = [0] * m

    def rec(i, g):
        if i == m:
            yield a, g
        else:
            for h in range(g + 2):
                a[i] = h
                yield from rec(i + 1, max(g, h))

    yield from rec(0, 0)


def omissions(m):
    return [(1 << j) | (1 << ((j + 1) % m)) for j in range(m)]


def cyclic():
    for m in range(3, 10):
        scores = [-1000] * (m + 1)
        for cells, g in partitions(m):
            charge = sum(len({x, y} - {0}) for x, y in zip(cells, cells[1:] + cells[:1]))
            z = cells.count(0)
            for r in range(2, g + 1):
                cur = m - z + (r - 1) * g - r * r + r * m - charge
                scores[r] = max(scores[r], cur)
        for r in range(2, m + 1):
            prediction = r * (2 * m - r) - 2 * m
            assert scores[r] == prediction, "cycle rank profile"
        # Independent biclique calculation by all row subsets.
        blocked = omissions(m)
        rectangles = []
        for left in range(1, 1 << m):
            width = sum((left & x) == 0 for x in blocked)
            if width:
                rectangles.append(width + left.bit_count())
        assert max(rectangles) == m - 1, "largest cycle rectangle"
        threshold = max([Fraction(max(rectangles) - 1)] +
                        [Fraction(scores[r], r) for r in range(2, m + 1)])
        gap = max([0] + [scores[r] - (m - 1) * r for r in range(2, m + 1)])
        predicted = max(0, (m + 1) ** 2 // 4 - 2 * m)
        assert gap == predicted, "cycle excess dimension"
        if m >= 6:
            prime_test = (m - 1 > threshold)
            ci_test = (m - 1 >= threshold)
            assert not prime_test, "cycle equality is nonprime"
            assert ci_test == (m == 6), "cycle CI boundary"
        print("cycle m", m, "real threshold", threshold, "excess at m-1", gap)



def gaussian(p, n, r):
    return prod(p ** n - p ** i for i in range(r)) // prod(
        p ** r - p ** i for i in range(r))


def finite(m, p):
    """Count actual affine solutions and edge-supported matrices separately."""
    d = m - 1
    masks = omissions(m)
    full = (1 << m) - 1
    # U with fixed column space W: choose a full-rank t by d coefficient
    # array. Each right vector has p^d / |proj_N W| choices. A supported
    # column of a different matrix A has |W intersect F^N| choices.
    all_pairs = 0
    incidence = [0] * (m + 1)
    for t in range(m + 1):
        coefficients = prod(p ** d - p ** i for i in range(t))
        subspaces = 0
        for rows in planes(m, t, p):
            subspaces += 1
            if p == 2:
                bits = [0]
                for row in rows:
                    w = sum(x << j for j, x in enumerate(row))
                    bits += [u ^ w for u in bits]
                sizes = [(sum(u & (full ^ h) == 0 for u in bits),
                          sum(u & h == 0 for u in bits)) for h in masks]
            else:
                # Only p^2 coefficient choices for vectors on the omitted
                # pair. The complementary support uses a two-row rank.
                piv = [row.index(1) for row in rows]
                sizes = []
                for j, h in enumerate(masks):
                    sel = [i for i, k in enumerate(piv) if h >> k & 1]
                    outside = [k for k in range(m) if not (h >> k & 1)]
                    small = sum(all(sum(c * rows[i][k] for i, c in zip(sel, coeff))
                                    % p == 0 for k in outside)
                                for coeff in product(range(p), repeat=len(sel)))
                    pairs = [(v[j], v[(j + 1) % m]) for v in rows]
                    pivot = next(((x, y) for x, y in pairs if x or y), None)
                    rank = 0 if pivot is None else 1 + int(any(
                        (x * pivot[1] - y * pivot[0]) % p for x, y in pairs))
                    sizes.append((small, p ** (t - rank)))
            if coefficients:
                all_pairs += coefficients * p ** ((d - t) * m) * prod(i for i, _ in sizes)
            incidence[t] += prod(j for _, j in sizes)
        assert subspaces == gaussian(p, m, t)
    exact = incidence[:]
    for r in range(m + 1):
        exact[r] -= sum(exact[i] * gaussian(p, m - i, r - i) for i in range(r))
    assert min(exact) >= 0 and exact[0] == 1
    assert sum(exact) == p ** (m * (m - 2))
    expected = 2 * m * d - m * (m - 2)
    reconstructed = sum(n * p ** (expected - d * r) for r, n in enumerate(exact))
    assert reconstructed == all_pairs, "finite stress identity"
    print("m,p", (m, p), "orthogonal assignments", all_pairs,
          "normalized", Fraction(all_pairs, p ** expected))


if __name__ == "__main__":
    recognition()
    cyclic()
    for case in ((4, 3), (5, 3), (6, 2), (6, 3), (7, 2)):
        finite(*case)
