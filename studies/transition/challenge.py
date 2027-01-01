"""Compute exact four-column distances by symplectic orbit counts.

Group by the actual right kernel and the radical dimension of the Gram
form. The left kernel given these variables is uniform on one orbit under
the symplectic group in both laws. Thus the aggregation preserves TV.
The n=2 case is independently tested by enumerating all column entries.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import prod

T = 4
Q = 3
EDGES = tuple(combinations(range(T), 2))
ROWS = list(product(range(Q), repeat=T))
LINES = [x for x in ROWS if next((a for a in x if a), 0) == 1]
LINES_IN = {(Q**d - 1) // (Q - 1): d for d in range(T + 1)}


def annihilator(rows):
    mask = 0
    for j, x in enumerate(LINES):
        if all(sum(u * v for u, v in zip(x, row)) % Q == 0 for row in rows):
            mask |= 1 << j
    return mask


def subspaces():
    hyper = {annihilator([x]) for x in LINES}
    spans = {annihilator([])}
    for _ in range(T):
        spans |= {v & w for v in spans for w in hyper}
    dims = {s: LINES_IN[s.bit_count()] for s in spans}
    assert len(dims) == 212
    return dims


def radical(gram):
    a = [[0] * T for _ in range(T)]
    for (i, j), v in zip(EDGES, gram, strict=True):
        a[i][j], a[j][i] = v, -v
    return annihilator(a)


def injections(n, symplectic_dim, radical_dim):
    # Send a symplectic basis first. The remaining vectors form an
    # independent totally isotropic frame in the orthogonal complement.
    m = n - symplectic_dim
    if m < 2 * radical_dim:
        return 0
    ans = prod(
        (Q ** (n - h) - 1) * Q ** (n - h - 1) for h in range(0, symplectic_dim, 2)
    )
    return ans * prod(Q ** (m - i) - Q**i for i in range(radical_dim))


def joint(n):
    dims = subspaces()
    result = {}
    for gram in product(range(Q), repeat=len(EDGES)):
        rad = radical(gram)
        u = dims[rad]
        law = Counter()
        for r, k in dims.items():
            if r & ~rad:
                continue
            count = injections(n, T - u, u - k)
            if count:
                law[r, u] += count
        if law:
            result[gram] = law
    assert sum(r.total() for r in result.values()) == Q ** (n * T), "total orbit size"
    return result


def direct():
    out = defaultdict(Counter)
    rows = {x: annihilator([x]) for x in ROWS}
    for x, y in product(ROWS, repeat=2):
        h = tuple((x[i] * y[j] - y[i] * x[j]) % Q for i, j in EDGES)
        ker = rows[x] & rows[y]
        out[h][ker, T - 2 * int(any(h))] += 1
    return out


def distances(n):
    data = joint(n)
    base = Counter()
    for c in data.values():
        base.update(c)
    N = base.total()
    best = {}
    best_zero = {}
    num = 0
    for size in range(len(EDGES) + 1):
        for mask in combinations(range(len(EDGES)), size):
            deg = max(sum(i in EDGES[e] for e in mask) for i in range(T))
            buckets = defaultdict(Counter)
            for gram, c in data.items():
                buckets[tuple(gram[i] for i in mask)].update(c)
            assert sum(b.total() for b in buckets.values()) == N
            for tau, c in buckets.items():
                num += 1
                z = c.total()
                # Sum the positive part. Points outside the support
                # of the conditional law never contribute positively.
                diff = sum(max(0, w * N - z * base[x]) for x, w in c.items())
                gap = Fraction(diff, N * z)
                if not any(tau):
                    best_zero[deg] = max(gap, best_zero.get(deg, 0))
                if deg not in best or gap > best[deg][0]:
                    best[deg] = (gap, mask, tau)
    assert best[0][0] == 0 and num == 4096, "coverage of prescriptions"
    print(n, num, "feasible laws")
    for degree, (gap, mask, tau) in sorted(best.items()):
        print(degree, gap, [EDGES[e] for e in mask], tau)
    print("best zero at degree one", best_zero[1])
    assert all(best[i][0] < best[i + 1][0] for i in range(3)), "monotone maxima"
    if n == 4:
        assert best[1][0] == Fraction(2123487040, 10983291147), (
            "square matching distance"
        )
    if n == 8:
        assert best[1][1:] == ((0, 5), (1, 1)), "maximum witness"
        assert best[1][0] > Fraction("0.0620"), "lower distance nonzero"
        assert best_zero[1] < Fraction("0.0512"), "upper distance zero"
        assert best[1][0] > best_zero[1], "nonzero mask strictly larger"
        assert best[1][0] == Fraction(2154909180091, 34738832987163), (
            "four-column maximum"
        )
    return [best[i][0] for i in range(4)]


if __name__ == "__main__":
    assert joint(2) == direct(), "exact four-column orbit counts"
    for n in (4, 6, 8):
        distances(n)
