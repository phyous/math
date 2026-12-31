"""Exact combinatorial checks and planar symmetry checks in quadratic rings."""

from functools import cache
from itertools import combinations, product


@cache
def partitions(n):
    if n == 0:
        return ((),)
    return tuple(
        (k,) + tail
        for k in range(1, n + 1)
        for tail in partitions(n - k)
        if not tail or k <= tail[0]
    )


@cache
def packs(packets, bins):
    """Largest first, constrained only by exact remaining integer room."""
    if not packets:
        return not bins
    if len(packets) < len(bins) or not bins:
        return False
    x = packets[-1]
    for i, c in enumerate(bins):
        if x > c or (i and bins[i - 1] == c):
            continue
        rest = bins[:i] + bins[i + 1 :] + ((c - x,) if c > x else ())
        if packs(packets[:-1], tuple(sorted(rest))):
            return True
    return False


@cache
def coarsen(a):
    """Second algorithm. Merge pairs of piles in arbitrary order."""
    out = {a}
    for i, j in combinations(range(len(a)), 2):
        b = [x for k, x in enumerate(a) if k != i and k != j]
        out.update(coarsen(tuple(sorted([*b, a[i] + a[j]]))))
    return frozenset(out)


@cache
def threshold(bins):
    return 1 + max((len(b) for b in partitions(sum(bins)) if not packs(b, bins)), default=0)


def mas(bins, k):
    n = sum(bins)
    return max(
        threshold(bins),
        1 + max((n // d for d in range(2, n + 1) if n % d == 0 and k % d != 0), default=0),
    )


def arithmetic():
    comparisons = sectors = 0
    for n in range(2, 17):
        rows = partitions(n)
        for a in rows:
            merged = coarsen(a)
            for b in rows:
                assert packs(a, b) == (b in merged)
                comparisons += 1
        for s in range(1, n):
            b = (1,) * s + (n - s,)
            assert threshold(b) == (n + s + 1) // 2
        # Enumerate cyclically repeated targets, including zero center mass.
        for d in range(2, n + 1):
            if n % d:
                continue
            N = n // d
            for center in range(N):
                for satellites in partitions(N - center):
                    b = tuple(sorted(satellites * d + ((center * d,) if center else ())))
                    red = tuple(sorted(satellites + ((center,) if center else ())))
                    need = threshold(b)
                    for a in partitions(N):
                        if len(a) >= need:
                            assert packs(a, red)
                            sectors += 1
    # A larger direct challenge to the inflation lemma. Only the individual
    # enlarged packet list needs to fit for its sector conclusion to follow.
    extra = 0
    for N in range(3, 17):
        for d in range(2, 6):
            for center in range(N // 2 + 1, N):
                for sat in partitions(N - center):
                    full = tuple(sorted(sat * d + (center * d,)))
                    reduced = tuple(sorted(sat + (center,)))
                    for packets in partitions(N):
                        inflated = packets[:-1] + (packets[-1] + (d - 1) * N,)
                        if packs(inflated, full):
                            assert packs(packets, reduced)
                            extra += 1
    print(extra, "successful inflated placements checked against their sectors")
    b = (2, 2, 12)
    bad = (1, 1, 1, 3, 3, 3, 4)
    assert not packs(bad, b) and threshold(b) == 8
    assert mas(b, 2) == 8 and mas(b, 1) == 9
    print(comparisons, "two-method packing comparisons,", sectors, "sector tests")
    print(
        "16 robots, loads 12/2/2, equally spaced opposite ends",
        mas(b, 2),
        "unequal distances",
        mas(b, 1),
    )


# Work in x+y*rho with rho^2=t*rho-1, t=0 for square lattice, t=1 for triangular.
def mul(p, q, t):
    x, y = p
    a, b = q
    return x * a - y * b, x * b + y * a + t * y * b


def norm(p, t):
    x, y = p
    return x * x + t * x * y + y * y


def order(points, t):
    """Recover all proper rotations by exact ratio comparisons around centroid."""
    n = len(points)
    sx = sum(x for x, y in points)
    sy = sum(y for x, y in points)
    w = [(n * x - sx, n * y - sy) for x, y in points]
    v = max(w, key=lambda p: norm(p, t))
    assert v != (0, 0)
    test = sorted(mul(z, v, t) for z in w)
    return sum(sorted(mul(z, u, t) for z in w) == test for u in set(w) if norm(u, t) == norm(v, t))


def geometry():
    cases = shrunk = 0
    for k, t, rot in [(2, 0, (-1, 0)), (3, 1, (-1, 1)), (4, 0, (0, 1)), (6, 1, (0, 1))]:
        pole = (100000, 0)
        markers = []
        for _ in range(k):
            markers.append(pole)
            pole = mul(pole, rot, t)
        assert len(set(markers)) == k and pole == markers[0]
        for cloud in [
            [(-1, 0), (1, 0)],
            [(1, 0), (0, 0), (2, 0)],
            [(x // 50000, y // 50000) for x, y in markers],
        ]:
            for counts in product(range(3), repeat=k):
                if not any(counts):
                    continue
                outside = [p for p, c in zip(markers, counts) for _ in range(c)]
                w = order(cloud + outside, t)
                assert k % w == 0
                if w == k:
                    assert len(set(counts)) == 1
                else:
                    shrunk += 1
                cases += 1
    # A short, poorly separated marker radius makes the lemma false.
    # A square viewed as two putative poles and two cloud sites has order four.
    assert order([(1, 0), (-1, 0), (0, 1), (0, -1)], 0) == 4
    print(cases, "partial marker tests,", shrunk, "strict symmetry drops")


def perturb():
    # Old nonzero rotations force label equality on every orbit.
    # Use the canonical change to tangential movement in a straight arrangement.
    base = [(1, 0), (-1, 0), (3, 0), (-3, 0)]
    count = 0
    for labels in product(range(4), repeat=4):
        out = []
        for (x, y), z in zip(base, labels):
            sign = 1 if x > 0 else -1
            move = (0, z * sign) if abs(x) == 1 else (z * sign, 0)
            out.append((1000 * x + move[0], 1000 * y + move[1]))
        assert (order(out, 0) == 2) == (labels[0] == labels[1] and labels[2] == labels[3])
        count += 1
    # Radial displacements alone could keep a translated half-turn.
    assert order([(1001, 0), (-1000, 0), (3001, 0), (-3000, 0)], 0) == 2
    print(count, "mixed-direction perturbations and a false radial alternative")


if __name__ == "__main__":
    arithmetic()
    geometry()
    perturb()
