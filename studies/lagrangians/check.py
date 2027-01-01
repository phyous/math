"""Independent finite checks of graph, incidence and rank claims. Run with Python 3.11+."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import prod
from random import Random

# Reported additive exponent and leading coefficient in (1) and (2).
ADDITIVE = 5
STAR_COUNT = 4

# OpenAI Table 1, points and bit labels only. Letters denote 10 through 12.
FACES = """
013 019 023 029 13A 17A 17C 19C 234 249 34B 3AB
489 48B 567 56B 57A 5AB 67C 68B 68C 89C
""".split()
BITS = """
000 010 001 110 001 000 100 110 101 100 111 101
101 011 000 110 010 111 001 010 011 111
""".split()
ORDERS = [
    "57 5B 7A 67 17 68 6C 6B 8C 8B 89 AB 4B 24 3B 49 34 29 23 03 09 3A 01 9C 1A 1C 19 13",
    "02 24 23 29 03 09 01 34 49 48 4B 89 19 9C 13 1C 8C 17 1A 3A 3B 7C 6C 68 8B 67 6B 56 57 5B 5A 7A AB"
]
ORDERS = [[tuple(int(a, 16) for a in e) for e in word.split()] for word in ORDERS]


def degree(edges):
    return Counter(v for e in edges for v in e)


def graph_checks():
    shared = defaultdict(list)
    for face, bits in zip(FACES, BITS, strict=True):
        for u, v in combinations(face, 2):
            shared[int(u, 16), int(v, 16)].append(int(bits, 2))
    assert len(shared) == 33
    sep = {e: (i ^ j).bit_count() for e, (i, j) in shared.items()}
    assert min(sep.values()) == 1
    for d, edges in enumerate(ORDERS, 5):
        assert set(edges) == {e for e, x in sep.items() if d == 6 or x == 1}
        assert len(edges) == len(set(edges))
        assert [v for v in range(13) if degree(edges)[v] == 6] == [1, 3, 9, 11]
        assert max(degree(edges).values()) == 6

        # Superset of every critical path. Skip an arbitrary initial segment,
        # ignore any noncritical deletions, and retain only deleted endpoints.
        @lru_cache(None)
        def possible(i, killed):
            if i == len(edges):
                return 0
            best = possible(i + 1, killed)
            a, b = edges[i]
            if a not in killed and b not in killed:
                g = degree([e for e in edges[i:] if killed.isdisjoint(e)])
                assert g[a] + g[b] <= d + 2
                if g[a] + g[b] == d + 2 and min(g[a], g[b]) >= 2:
                    for x in (a, b):
                        best = max(best, 1 + possible(i + 1, killed | {x}))
            return best

        assert possible(0, frozenset()) == 3
        print("Host", len(edges), "edges, critical-step bound 3,", possible.cache_info().currsize, "states")

    cases = 0
    for d in range(5, 40):
        for a in range(2, 7):
            for b in range(a, 7):
                if a + b > min(d + 2, 8):
                    continue
                for m in range(1, 34):
                    if 2*m < a*b + 2*b - a or m < a + b - 1:
                        continue
                    h = d - 2 if d < 7 else d - 5
                    z = lambda n: min(n, h)
                    bonus = int(a + b == d + 2)
                    assert min(z(m - a), z(m - b)) + d + 1 - a - b + bonus >= z(m)
                    cases += 1
    tight = []
    for x, y in product(range(1, 7), repeat=2):
        for m in range(1, 34):
            if m >= x+y-1 and 2*m >= x*y+y and m >= x*y-y*(y-1)//2:
                assert 2*x+2*y-3 <= m+5
                if 2*x+2*y-3 == m+5:
                    tight.append((x, y, m))
    assert tight == [(1, 6, 6), (6, 1, 6)]
    print(cases, "recurrence cases, equality for one single", tight)


def gauss(n, k, q):
    if k < 0 or k > n:
        return 0
    return prod(q**n-q**i for i in range(k)) // prod(q**k-q**i for i in range(k))


def lag(D, q):
    return prod(q**i + 1 for i in range(1, D + 1))


def p(D, j, q):
    return F(lag(D - j, q), lag(D, q)) if j <= D else F(0)


def kernel_action(D, q, r, j):
    return sum(gauss(j, l, q)*gauss(D-r, 2-l, q)*q**((2-l)*(j-l))*p(D, 2+r-l, q)
               for l in range(j + 1))


def lines(D, q):
    # Canonical projective representatives.
    for i in range(2*D):
        for tail in product(range(q), repeat=2*D-i-1):
            yield (0,)*i + (1,) + tail


def direct_incidence():
    # Generate all Lagrangians in F_3^6 from triples of independent orthogonal
    # projective points. First enumerate isotropic lines and planes, with no
    # input from the formula being tested.
    q, D = 3, 3
    pts = list(lines(D, q))
    number = {v:i for i, v in enumerate(pts)}

    def orth(v, w):
        return sum(v[i]*w[i+D]-v[i+D]*w[i] for i in range(D)) % q == 0

    def point(v):
        a = next(x for x in v if x)
        return number[tuple((a*x)%3 for x in v)]

    def extend(basis, w):
        result = 0
        for coeff in product(range(3), repeat=len(basis)):
            row = list(w)
            for t, b in zip(coeff, basis):
                for k in range(6):
                    row[k] += t*b[k]
            result |= 1 << point([x%3 for x in row])
        return result

    planes = {}
    for i, u in enumerate(pts):
        for j in range(i+1, len(pts)):
            v = pts[j]
            if orth(u, v):
                planes[(1 << i) | extend((u,), v)] = u, v
    spaces = set()
    for mask, (u, v) in planes.items():
        for k, w in enumerate(pts):
            if mask >> k & 1 == 0 and orth(u, w) and orth(v, w):
                spaces.add(mask | extend((u, v), w))
                # Once found, the other containing Lagrangians are still needed.
    L = sorted(spaces)
    assert len(L) == 1120 and len(planes) == 3640
    assert set(x.bit_count() for x in L) == {13}
    rank = {gauss(i, 1, q): i for i in range(D + 1)}
    K = [bytes(gauss(rank[(u & v).bit_count()], 2, q) for v in L) for u in L]
    tests = 0
    for r, subsets in enumerate(([0], [1 << i for i in range(len(pts))], planes)):
        expected = [len(L)*kernel_action(D, q, r, j) for j in range(r+1)]
        assert all(y.denominator == 1 for y in expected)
        expected = list(map(int, expected))
        for W in subsets:
            inside = [j for j, v in enumerate(L) if W & v == W]
            for v, row in zip(L, K):
                assert sum(row[j] for j in inside) == expected[rank[(W & v).bit_count()]]
                tests += 1
    print("Direct F_3^6 incidence,", len(L), "Lagrangians,", tests, "exact action checks")


def star_weighted(D,q):
    P = F(gauss(D, 2, q) * q**((D-2)*(D-1)//2), lag(D, q))
    independent = prod(F(gauss(D-r, 2, q)*q**(2*r), gauss(D, 2, q)) for r in range(2, 12, 2))
    return q**12*P**6*(1-independent)

def sharpness():
    # Exact complement counts, then independent plane placements by quotients.
    for D in (12, 20, 34, 39, 50):
        errors = []
        for q in (3, 5, 11, 31, 101, 1009):
            mu = kernel_action(D, q, 0, 0)
            e1 = kernel_action(D, q, 1, 1) - kernel_action(D, q, 1, 0)
            e2 = kernel_action(D, q, 2, 2) - (q+1)*kernel_action(D, q, 2, 1) + q*kernel_action(D, q, 2, 0)
            assert 0 < mu*q**3 < 2 and 0 < e1*q**(D+1) < 4 and 0 < e2*q**(2*D-2) < 6
            ratio = q**(D-ADDITIVE)*star_weighted(D,q)
            errors.append(abs(ratio-1))
        assert errors[-1] < F(1, 200)
        print("One exact star, D =", D, "scaled error at q=1009", format(float(errors[-1]), ".7g"))



def circuits():
    """Compute all rank terms literally for one arbitrary linear circuit.

    A relation with all coefficients nonzero on C and no other independent
    relation gives rank |S| - [C subset S] on every family S of slots.
    The two extra equations in section 5.3 are tested separately from ranks.
    """
    rng = Random(35_66)
    seen, penalties = Counter(), Counter()
    big = ORDERS[-1]
    graphs = [big, ORDERS[0]] + [[e for e in big if x in e] for x in range(13)]
    graphs += [rng.sample(big, rng.randrange(3, 33)) for _ in range(250)]
    for it, G in enumerate(graphs):
        deg = degree(G)
        pairs = sorted(G, key=lambda e: -(deg[e[0]] + deg[e[1]]))
        slots = [e for e in pairs for _ in range(2)]
        end = [0]*13
        prev = []
        for i, (u,v) in enumerate(slots):
            prev.append((end[u], end[v]))
            end[u] |= 1 << i
            end[v] |= 1 << i
        m = len(pairs)
        D = m+6
        for i, (u,v) in enumerate(slots):
            if i < 2:
                continue
            W = (1 << i)-1
            left, right = prev[i]
            trials = {W, left, right, left|right, rng.getrandbits(i)}
            if it < 2:
                trials.update(1 << j for j in range(i))
                trials.update((1 << j) | (1 << k) for j,k in combinations(range(i), 2))
            for t in trials:
                if not t or t == left & right:
                    continue
                C = t | (1 << i)

                def rank(mask):
                    return mask.bit_count() - int(mask & C == C)

                exponent = -2*m
                for j, (U,V) in enumerate(prev):
                    a, b = rank(U), rank(V)
                    if j != i:
                        exponent += a+b-rank(U|V)
                    else:
                        r = rank(U | (1 << i)) + rank(V | (1 << i)) - a-b
                        assert r in (1, 2)
                        seen[r] += 1
                        exponent += a+b-r*D + (rank(W) if r == 2 else 0)
                        if r == 2 and deg[u]+deg[v]-(m-1-i//2) == 8:
                            # Directly find disjoint earlier edges at the two
                            # endpoints for the extra orthogonality argument.
                            prior = pairs[:i//2]
                            assert any(set(e).isdisjoint(f) for e in prior if u in e for f in prior if v in f)
                            penalties[exponent > 5-D] += 1
                            exponent -= 2
                star = m == 6 and max(deg.values()) == 6
                assert exponent <= ADDITIVE-D-int(not star), "one-relation count loses the orthogonality saving"
                if exponent == ADDITIVE-D:
                    seen["star"] += 1
    assert all(seen[k] for k in (1, 2, "star")) and penalties[True]
    print("One-relation sequences", seen[1], "single,", seen[2], "double,", seen["star"], "sharp stars")
    print("Omitting orthogonality at the boundary would lose the desired exponent in", penalties[True], "cases")


if __name__ == "__main__":
    graph_checks()
    circuits()
    direct_incidence()
    sharpness()
