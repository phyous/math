"""Fixed-candidate percentile distortion. Exact integer and rational checks."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations, product
from math import lcm


def cutoffs(s):
    """Scores are nonincreasing nonnegative integers, with positive first score."""
    assert s[0] > 0 and min(s) >= 0 and sorted(s, reverse=True) == list(s)
    v = [F(t, s[0]) for t in s]
    K, g = sum(v[:-1]), v[-2]
    start = K / (K + 1)
    if len(v) == 2:
        return start, F(1, 2), None
    delta = K*K - g
    choices = []
    for j in range(2, len(v)):
        r, t = v[j-2:j]
        H, Y = K*r + g*t, r + K*t
        tot = delta + H + Y
        choices.append((H/tot, Y/tot, delta/tot, j))
    h, y, x, j = min(choices)
    assert 0 <= h <= 1 - start and h + y + x == 1
    return start, h, (y, x, j)


def compressed(s, rows, alpha=None):
    """Expand weighted ballot types by their denominator, keeping counts compressed.
    Verify rank consistency, shortest-path realization and the full Hall test.
    Candidate 0 is w, candidate 1 is c. No two-budget relaxation is used.
    """
    rows = [(F(u), tuple(b), tuple(d)) for u, b, d in rows if u]
    assert all(u > 0 for u, _, _ in rows) and sum(u for u, _, _ in rows) == 1
    n = lcm(*(u.denominator for u, _, _ in rows))
    m = len(s)
    q = [0] * m
    votes = []
    for u, b, d in rows:
        assert sorted(b) == list(range(m))
        assert [d[c] for c in b] == sorted(d)
        for j, c in enumerate(b):
            q[c] += int(n*u) * s[j]
        votes.append((int(n*u), sum(1 << c for c in b[b.index(0):])))
    for mask in range(1, 1 << m):
        demand = sum(q[c] for c in range(m) if (mask >> c) & 1)
        supply = sum(w for w, allowed in votes if allowed & mask)
        assert demand <= supply * sum(s), (s, rows, mask)
    # Verify all bipartite edge distances by computing shortest paths
    # in the complete graph between the voter types and candidates.
    size = m + len(rows)
    infinity = 1000
    D = [[infinity] * size for _ in range(size)]
    for i in range(size):
        D[i][i] = 0
    for i, (_, _, d) in enumerate(rows, m):
        for c, t in enumerate(d):
            D[i][c] = D[c][i] = t
    for mid in range(size):
        for a in range(size):
            for b in range(size):
                D[a][b] = min(D[a][b], D[a][mid] + D[mid][b])
    for i, (_, _, d) in enumerate(rows, m):
        assert tuple(D[i][:m]) == d
    if alpha is None:
        return sum(u for u, b, _ in rows if b.index(0) < b.index(1))
    def cost(c):
        position = min(n, n*alpha.numerator // alpha.denominator + 1)
        for d, count in sorted((d[c], int(n*u)) for u, _, d in rows):
            position -= count
            if position <= 0:
                return d
        raise AssertionError
    return cost(0), min(cost(c) for c in range(m))


def rows5(m, h, y, x, j):
    result = []
    # Rotate the other m-2 candidates uniformly.
    for shift in range(m - 2):
        others = list(range(2 + shift, m)) + list(range(2, 2 + shift))
        result.append((h/(m-2), [0] + others + [1], [5]*m))
        result.append((y/(m-2), others + [1, 0], [5] + [1]*(m-1)))
        ballot = others[:j-2] + [1, 0] + others[j-2:]
        result.append((x/(m-2), ballot, [1 if ballot.index(c) < j-1 else 3
                                       for c in range(m)]))
    return result


def check_vector(s):
    m = len(s)
    start, beta, triple = cutoffs(s)
    normal = list(range(m))
    b = [1, 0] + normal[2:]
    # A pseudometric witness with zero optimal percentile.
    zero = [(start, b, [2, 0] + [2]*(m-2)),
            (1-start, [0] + normal[2:] + [1], [1]*m)]
    worst, best = compressed(s, zero, start - F(1, 100))
    assert worst >= 1 and best == 0
    three = [(F(1, 2), [0] + normal[2:] + [1], [1]*m),
             (F(1, 2), b, [3, 1] + [3]*(m-2))]
    for alpha in [1-beta, F(1)]:
        assert compressed(s, three, alpha) == (3, 1)
    if triple is None:
        return 0
    y, x, j = triple
    assert compressed(s, rows5(m, beta, y, x, j)) == beta
    if start == 1-beta:
        return 0
    for z in [F(0), F(1, 2), F(9999, 10000)]:
        alpha = start + z * (1-beta-start)
        H = 1-alpha
        # First interpolate with the all-last and all-first mixture.
        lam = (H-beta) / (2*(start-beta))
        h1 = beta + lam*(start-beta)
        y1 = (1-lam)*y + lam*(1-start)
        x1 = (1-lam)*x
        # Then add all-first voters until just below H.
        h = H - min((H-h1)/2, y1*alpha/(2*(1-h1)))
        y2 = y1*(1-h)/(1-h1)
        x2 = x1*(1-h)/(1-h1)
        assert h < H < y2 + h
        assert compressed(s, rows5(m, h, y2, x2, j), alpha) == (5, 1)
    return 3


def small_profiles(m, cap, scores):
    """Check pair-support and near-coalition bounds on arbitrary profiles.
    A candidate subset containing c stands for a possible set of near
    candidates. All near voters rank c over w and have their top in it.
    """
    scores = [(s, *cutoffs(s)[:2]) for s in scores]
    ballots = list(permutations(range(m)))
    masks = [sum(1 << c for c in b[b.index(0):]) for b in ballots]
    top = [1 << b[0] for b in ballots]
    prefer = [b.index(0) < b.index(1) for b in ballots]
    subsets = range(1, 1 << m)
    test = []
    for s, start, beta in scores:
        subtotal = [[sum(s[j] for j in range(m) if mask & (1 << b[j]))
                     for b in ballots] for mask in range(1 << m)]
        test.append((s, start, beta, subtotal))
    profiles = passed = 0
    for n in range(1, cap + 1):
        for P in combinations_with_replacement(range(len(ballots)), n):
            profiles += 1
            supply = [sum(bool(masks[i] & mask) for i in P) for mask in range(1 << m)]
            cuts = [z for z in subsets if supply[z] < n]
            h = sum(prefer[i] for i in P)
            for s, start, beta, subtotal in test:
                if any(sum(subtotal[z][i] for i in P) > supply[z]*sum(s) for z in cuts):
                    continue
                passed += 1
                assert h*beta.denominator >= n*beta.numerator
                for z in range(2, 1 << m, 4):
                    near = sum(not (masks[i] & z) and bool(top[i] & z) for i in P)
                    assert near*start.denominator <= n*start.numerator
    return profiles, passed


def main():
    count = five = 0
    for m in range(2, 8):
        for tail in combinations_with_replacement(range(4), m-1):
            s = (3, *reversed(tail))
            five += check_vector(s)
            count += 1
    for s, expected in [((1,1,0,0), (F(2,3), F(2,9))),
                        ((1,0,0), (F(1,2), F(1,3))),
                        ((1,0,0,0), (F(1,2), F(0))),
                        ((1,1,1,1), (F(3,4), F(1,4)))]:
        assert cutoffs(s)[:2] == expected
    # Nine-voter example. A uniform ranking order on the two remaining
    # candidates happens to suffice here, without any symmetrization.
    example = [(F(2,9),(0,2,3,1),(5,5,5,5)),
               (F(3,9),(2,3,1,0),(5,1,1,1)),
               (F(4,9),(1,0,2,3),(3,1,3,3))]
    for alpha in (F(2,3), F(3,4), F(7,9)-F(1,10**8)):
        assert compressed((1,1,0,0), example, alpha) == (5,1)
    assert compressed((1,1,0,0), example, F(7,9)) == (5,5)
    print(count, "score vectors,", five, "verified 5-fold witnesses.")
    exhaustive = [small_profiles(m, cap, [(2,*reversed(tail)) for tail in
                   combinations_with_replacement(range(3), m-1)]) for m, cap in [(3,7),(4,4)]]
    print("Profiles and qualifying profile-vector pairs:", tuple(map(sum, zip(*exhaustive))))
    for k in range(1, 5):
        s = (1,)*k + (0,)*(4-k)
        start, beta, _ = cutoffs(s)
        print("Four candidates, approve", k, "finite from", start, "three from", 1-beta)


if __name__ == '__main__':
    main()
