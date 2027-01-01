"""Independent tests for utility-only scores. Python 3.10+, exact integers."""

from fractions import Fraction
from itertools import combinations
from math import comb, isqrt

PAIR_FACTOR = Fraction(9, 8)
from random import Random


def score(a, b):
    s, t = (a | b).bit_count(), (a & b).bit_count()
    u, v = PAIR_FACTOR.numerator, PAIR_FACTOR.denominator
    return s * (u * s + 2 * v * t), u * s + v * t or 1


def compositions(n, k):
    if k == 1:
        yield (n,)
    else:
        for i in range(n + 1):
            for tail in compositions(n - i, k - 1):
                yield (i,) + tail


def two():
    u, w = PAIR_FACTOR.numerator, PAIR_FACTOR.denominator
    tested = bad = local = 0
    # Empty ballots add no constraints. Enumerate all multisets of ballots.
    for counts in compositions(15, 8):
        S = [0] * 3
        offset = 0
        for mask, count in enumerate(counts):
            part = ((1 << count) - 1) << offset
            offset += count
            for j in range(3):
                if mask >> j & 1:
                    S[j] |= part
        if not all(S):
            continue
        a, b, c = S
        if a.bit_count() < b.bit_count():
            a, b = b, a
        s, t = (a | b).bit_count(), (a & b).bit_count()
        d = b.bit_count()
        v = (c & a & ~b).bit_count()
        z = (c & ~(a | b)).bit_count()
        oldnum, oldden = score(a, b)
        newnum, newden = score(a, c)
        if 2 * d >= s:
            # Price s/2, the shared payers split the residual shortfalls.
            pay_a = s - 2 * (a & ~b).bit_count()
            pay_b = s - 2 * (b & ~a).bit_count()
            assert min(pay_a, pay_b) >= 0 and pay_a + pay_b == 2 * t
            violates = 2 * w * z > u * s
        else:
            # Price d. The entire smaller winner set spends, remaining
            # voters on A pay d/(s-d).
            violates = w * (z * (s - d) + v * (s - 2 * d)) > u * d * (s - d)
        if violates:
            assert newnum * oldden > oldnum * newden
            bad += 1
        elif all(u * oldden <= oldnum * w for u, w in [score(a, c), score(b, c)]):
            local += 1
        tested += 1
    assert local > 0 and bad > 0
    print("Three-candidate tests, bad payments, local maxima", tested, bad, local)


def hist(a, b):
    return len(a & b), len(a ^ b), 25 - len(a | b)


def witness():
    a = set(range(11))
    b = set(range(5, 16))
    c = set(range(16, 25))
    x, y = hist(a, b), hist(a, c)
    assert x == (6, 10, 9) and y == (0, 20, 5)
    assert hist(b, c) == y
    assert Fraction(len(c) * 2, len(a | b)) == Fraction(9, 8)
    A = set(range(16))
    B = set(range(16, 20))
    assert hist(A, B) == y
    S = {3, 7, 11, 12, 13, 14}
    groups = [{x ^ i for x in S} for i in A]
    assert all(sum(x in g for g in groups) == 6 for x in A)
    assert all(hist(A, g) == x and len(g) == 6 for g in groups)
    for d, e in combinations(groups, 2):
        assert len(d & e) == 2 and len(d | e) == 10
        assert Fraction(len(A) - len(d | e), len(d | e) // 2) > Fraction(9, 8)
    assert Fraction(6 * (len(A) - len(B)), len(groups) * len(B)) == Fraction(9, 8)
    assert Fraction(*score((1 << 16) - 1, ((1 << 4) - 1) << 16)) == 20
    assert Fraction(*score((1 << 11) - 1, ((1 << 11) - 1) << 5)) == 20
    print("Biplane intersections", comb(len(groups), 2), "scores", 20, 20)


def odd():
    checked = 0
    for l in range(1, 6):
        r = l + 1
        k = l + r
        alpha = Fraction(2 * r - 1, 2)
        d = 2 * l + 1
        D = l * r * d
        n = D + k * r + r * r + 5 * d + 10
        for t in range(1, r + 1):
            zeros, remainder = divmod(D + t, l)
            base = [r] * t + [0] * zeros
            if remainder:
                base.append(l - remainder)
            base += [l] * (n - len(base))
            assert sum(base) == n * l - D
            groups = []
            for h in range(d):
                group = [n - 1 - h] + list(
                    range(t + (t - 1) * h, t + (t - 1) * (h + 1))
                )
                assert all(base[i] == 0 for i in group[1:])
                assert base[group[0]] == l
                groups.append(group)
            assert len(set().union(*map(set, groups))) == d * t
            # A larger price than t/r cannot be charged to the leaders.
            p = Fraction(t, r)
            assert d * t - l * p > d * alpha * p
            assert sum(u == l for u in base) > (k + alpha) * r
            for j in range(1, r + 1):
                for chosen in combinations(range(d), j):
                    x = base.copy()
                    for i in range(t):
                        x[i] -= j
                    for index in chosen:
                        for i in groups[index]:
                            x[i] += 1
                    assert min(x) >= 0 and max(x) == r
                    assert sum(x) == n * l - D and x.count(r) == j
                    checked += 1
    print("Odd-seat utility transitions", checked)


def spokes():
    rng = Random(273)
    tested = 0
    for d in (1, 2, 7, 50):
        k = 140 * d
        for run in range(500):
            t = rng.randrange(9 * d + 1)
            x = [10 * d] * 6
            y = [10 * d] * 6
            paid_by_A = rng.randrange(t + 1)
            x[0] -= paid_by_A
            y[0] -= t - paid_by_A
            for z in (x, y):
                for _ in range(10 * d):
                    z[rng.randrange(6)] += 1
            j = min(range(1, 6), key=lambda i: x[i] + y[i])
            assert x[j] + y[j] <= 264 * d // 10

            def counts(x, y, t, h, i):
                return [sum(x) + h, sum(y) + h] + [
                    z[l] + (t if i == l else 0) for z in (x, y) for l in range(6)
                ]

            old = counts(x, y, t, 0, 0)
            for z in (x, y):
                z[0] += t
                z[j] -= 9 * d
            assert min(x + y) >= 0
            new = counts(x, y, 9 * d, 9 * d - t, j)
            assert sum(new) == 2 * k and old == new
            assert x[j] + y[j] + 9 * d < 18 * d
            tested += 1
    print("Bipartite transfers", tested)




def opposing_profiles():
    # Search a family of potential two-profile obstructions. Union s,
    # intersection t, and second small support p force an outside group
    # z = (s-t)/2+p in the first profile to match the swapped histogram.
    # The two designated pairs require factors 2z/s and t(s-p)/(sp)
    # in a regular block design. We optimize the arithmetic first, then
    # separately construct and check the first maximizing profile pair.
    best, parameters = Fraction(0), None
    for s in range(2, 65):
        for t in range(1, s):
            if (s - t) % 2:
                continue
            for p in range(1, s // 2 + 1):
                z = (s - t) // 2 + p
                score1 = Fraction(2 * z, s)
                score2 = Fraction(t * (s - p), s * p)
                if min(score1, score2) > best:
                    best = min(score1, score2)
                    parameters = s, t, p, z
    s, t, p, z = parameters
    assert s & (s-1) == 0
    U = set(range(s))
    # Find a translation design from scratch, without using the listed S.
    for block in combinations(range(s), t):
        blocks = [{a ^ b for a in block} for b in range(s)]
        if all(2 * Fraction(s, len(d | e)) - 2 >= best
               for d, e in combinations(blocks, 2)):
            break
    else:
        raise AssertionError("could not realize the winning arithmetic profile")
    q = (s+t)//2
    election1 = [set(range(q)), set(range(s-q, s)), set(range(s, s+z))]
    election1 += [{i} for i in range(s-1)]
    election2 = [U, set(range(s, s+p)), *blocks]
    assert len(election1) == len(election2) == s+2

    # Necessary price bounds for a whole collection of losers simultaneously.
    # Count each voter's residual once per approval in that collection. A
    # payment of one to a winner reduces the sum by at most the maximum
    # multiplicity among that winner's supporters.
    def necessary(election, i, j):
        W = election[i], election[j]
        price = min(len(W[0]), len(W[1]), Fraction(len(W[0] | W[1]), 2))
        losers = [C for h, C in enumerate(election) if h not in (i,j)]
        def test(group):
            deg = [sum(x in C for C in group) for x in range(s+z)]
            reduction = sum(max(deg[x] for x in B) for B in W)
            return (Fraction(sum(deg), price) - reduction) / len(group)
        return max(test(losers), max(test([C]) for C in losers))

    def histogram(A, B):
        return len(A & B), len(A ^ B), s+z-len(A | B)
    X = histogram(*election1[:2])
    Y = histogram(*election2[:2])
    assert X != Y
    for election, permitted in ((election1, Y), (election2, X)):
        assert necessary(election, 0, 1) == best
        possible = {histogram(election[i], election[j])
                    for i,j in combinations(range(len(election)), 2)
                    if necessary(election, i, j) < best}
        assert possible == {permitted}, "a profile admits a competing histogram"
    assert PAIR_FACTOR >= best, "pair bound below necessary residual factor"
    assert PAIR_FACTOR == best, "claimed exact pair value differs from the obstruction"


    # The two distinguished committees are local maxima, with explicit
    # feasible payments at equality. A small downward perturbation of the
    # budget factor would already fail on these voters.
    for e, price in ((election1, Fraction(s,2)), (election2, Fraction(p))):
        def evaluate(i, j):
            a, b = (sum(1 << x for x in e[a]) for a in (i,j))
            return Fraction(*score(a,b))
        assert evaluate(0,1) == max(evaluate(i,j)
                                    for i,j in combinations(range(len(e)),2))
        pay = [{x: (Fraction(1, int(x in e[0]) + int(x in e[1]))
                    if e is election1 else price / len(B)) for x in B}
               for B in e[:2]]
        assert all(sum(row.values()) == price for row in pay)
        left = [1 - sum(row.get(x, 0) for row in pay) for x in range(s+z)]
        assert min(left) >= 0
        high = max(sum(left[x] for x in C) for C in e[2:])
        assert high == price * PAIR_FACTOR, "payment endpoint misses the pair factor"
    # For t/s = x the balanced-branch envelope after clearing denominators
    # is x^2 + (2a-3)x + a(a-1). Its minimum is at x=3/2-a.
    a = PAIR_FACTOR
    assert 0 <= 3-2*a <= 2 and 4*a*(a-1) == (2*a-3)**2
    print("Two-profile search", parameters, "block", block, "factor", best)


def square_endpoint(k):
    return (k+1)**2 // 4


def odd_endpoint(k):
    return (k+1)//2


def near_boundary():
    # In the closed-family proof only multiplicities grow with d. Work
    # with class counts directly, including alpha within 10^-80 of R.
    for h in (1, 2, 7, 10, 31):
        k, R = 2*h+1, h+1
        for gap in (Fraction(1, 3), Fraction(1, 10**6), Fraction(1, 10**80)):
            alpha = odd_endpoint(k)-gap
            d = h // gap + 1
            D = h*R*d
            n = D+2*R+(k+R)*R+d+1
            for t in range(1,R+1):
                price = Fraction(t, R)
                assert d*t-h*price > d*alpha*price, "odd-seat residual certificate failed"
                assert n-D-t-t > (k+alpha)*R
                assert (D+t)//h >= (t-1)*d
                assert n-D-t-t >= d
                for j in range(1,R+1):
                    # The old leaders fall to R-j. Each chosen group
                    # promotes one h and t-1 voters of level <h.
                    assert 0 <= R-j < R
                    assert (R-j)*t + j*(h+1) + j*(t-1) == R*t + j*h
        assert odd_endpoint(k)**2 == square_endpoint(k), "odd sizes must attain the endpoint"


def thiele():
    # Compare the reported squared threshold against deletion/addition
    # ratios for the stated weights and perturbations. Squared weights
    # allow exact arithmetic even for reciprocal square roots.
    count = 0
    for k in range(1,65):
        def ratios(w):
            return [j*j*w[j-1]/w[k-j] for j in range(1,k+1)]
        W = [Fraction(1, j) for j in range(1, k+1)]
        pivot = square_endpoint(k)
        assert max(ratios(W)) == pivot, "Thiele square endpoint mismatch"
        for weights in (W, [Fraction(1)]*k, [x*x for x in W],
                        [Fraction(1, 17+j) for j in range(k)]):
            cost = ratios(weights)
            for j in range(1,k+1):
                assert cost[j-1]*cost[k-j] == (j*(k-j+1))**2
                assert max(cost[j-1],cost[k-j]) >= j*(k-j+1)
            assert max(cost) >= pivot
        assert max(ratios([x*x for x in W])) == k*k
        assert max(ratios([Fraction(1)]*k)) == k*k
        if k == 21:
            assert pivot == 121, "twenty-one seat calibration changed"
        # Directly test near-extremal lower constructions. For a given
        # competitor i of the r concentrated seats survive, c common
        # seats survive, and e different extras enter. This exhausts the
        # possible scores without materializing the repeated voters.
        if k > 22:
            continue
        for r in range(1,k+1):
            q = k-r
            a = 10**10
            b = isqrt(a*a*(q+1)//r)
            d = 10**12
            assert b*b*r <= a*a*(q+1)
            for i in range(r+1):
                for c in range(q+1):
                    e = k-i-c
                    assert e <= d
                    if c < q:
                        assert i <= r and c+1 <= q
                    else:
                        # e extras gain b / sqrt(q+1) each. Each of
                        # the r-i lost seats costs at least a / sqrt(r).
                        assert e*e*b*b*r <= (r-i)**2*a*a*(q+1)
                    count += 1
            necessary = Fraction(r*d*b-q*a, d*a)
            assert necessary**2 <= ratios(W)[r-1]
            assert (necessary+Fraction(1,10**7))**2 > ratios(W)[r-1]
    print("Thiele competitors", count)


def local_maxima():
    # Exact signs of weighted score differences on sampled profiles.
    # Work in the square-free basis, then bound nonzero linear combinations
    # of radicals between rational endpoints.
    def positive(difference):
        rad = {}
        for j, count in enumerate(difference, 1):
            a = max(x for x in range(1,j+1) if j % (x*x) == 0)
            b = j//(a*a)
            rad[b] = rad.get(b,0)+Fraction(count,a*b)
        if not any(rad.values()):
            return False
        lo = hi = 0
        for b, coeff in rad.items():
            z = isqrt(b << 160)
            lo += min(z*coeff,(z+1)*coeff)
            hi += max(z*coeff,(z+1)*coeff)
        assert hi < 0 or lo > 0
        return lo > 0

    tested, accepted = 0, 0
    rng = Random(5727)
    for k in range(2,8):
        for _ in range(12):
            n = rng.randrange(7,22)
            C = set(range(k+2))
            votes = [set(rng.sample(range(n),rng.randrange(1,n+1))) for c in C]
            scores = {}
            for choice in combinations(range(k+2),k):
                W = frozenset(choice)
                x = [sum(i in votes[c] for c in W) for i in range(n)]
                scores[W] = [sum(t>=j for t in x) for j in range(1,k+1)]
            for W, old in scores.items():
                tested += 1
                if any(positive([a-b for a,b in zip(scores[W-{c}|{d}],old)])
                       for c in W for d in C-W):
                    continue
                accepted += 1
                tight = []
                for r in range(1,k+1):
                    for T in combinations(W,r):
                        support = set().union(*(votes[c] for c in T))
                        tight.append((Fraction(len(support),r),support))
                p = min(value for value,_ in tight)
                # Every feasible flow at p exhausts a minimizing support.
                for value, support in tight:
                    if value == p:
                        for c in C-W:
                            assert len(votes[c]-support)**2 <= p*p*square_endpoint(k)
    assert accepted >= 72
    print("Thiele committees and local maxima", tested, accepted)


def headline():
    opposing_profiles()
    near_boundary()
    thiele()
    local_maxima()


if __name__ == "__main__":
    headline()
    two()
    witness()
    odd()
    spokes()
