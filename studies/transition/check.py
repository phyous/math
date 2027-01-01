"""Direct two-kernel census, against signed character moments and inversion."""
from collections import Counter, defaultdict
from itertools import product, combinations
from math import prod

Q = 3


def lines(d):
    return [v for v in product(range(Q), repeat=d) if next((x for x in v if x), 0) == 1]


def bits(m):
    while m:
        b = m & -m
        yield b.bit_length() - 1
        m ^= b


def dot(x, y):
    return sum(a*b for a, b in zip(x, y)) % Q


def pair(x, y):
    return sum(x[j]*y[j+1] - x[j+1]*y[j] for j in range(0, len(x), 2)) % Q


def nullmask(v, points):
    return sum(1 << k for k, x in enumerate(points) if not dot(v, x))


def lattice(d):
    points = lines(d)
    ann = {v: nullmask(v, points) for v in product(range(Q), repeat=d)}
    full = (1 << len(points)) - 1
    sub = {full}
    for h in ann.values():
        sub.update([x & h for x in sub])
    sizes = {(Q**i - 1)//(Q-1): i for i in range(d + 1)}
    dim = {x: sizes[x.bit_count()] for x in sub}
    below = {x: [w for w in sub if (x & w) == w] for x in sub}
    return points, ann, dim, below


def orthogonal(x, points):
    return [v for v in points if all(not dot(v, points[i]) for i in bits(x))]


def symplectic_rank(u, points):
    """Twice the number of nondegenerate planes in the restricted space."""
    vecs = orthogonal(u, points)
    radical = sum(all(not pair(v, x) for x in vecs) for v in vecs)
    sizes = {(Q**i - 1)//(Q-1): i for i in range(5)}
    return sizes[len(vecs)] - sizes[radical]


def projected_zero(w, pts, omega):
    """The projected bivector vanishes iff it kills all pairs in W^0."""
    dual = orthogonal(w, pts)
    for x, y in combinations(dual, 2):
        v = (x[0]*y[1]-x[1]*y[0], x[0]*y[2]-x[2]*y[0],
             x[1]*y[2]-x[2]*y[1])
        if dot(v, omega):
            return False
    return True


def census():
    src, ar, dr, br = lattice(3)
    tgt, al, dl, bl = lattice(4)
    vectors = list(al)
    pairs = {(a, b): pair(a, b) for a, b in product(vectors, repeat=2)}
    dist = defaultdict(Counter)
    # Nullspaces are sets of projective points. No rank-only grouping.
    for a, b in product(vectors, repeat=2):
        partial = al[a] & al[b]
        key = pairs[a, b]
        for c in vectors:
            right = (ar[a[0], b[0], c[0]] & ar[a[1], b[1], c[1]] &
                     ar[a[2], b[2], c[2]] & ar[a[3], b[3], c[3]])
            left = partial & al[c]
            dist[key, pairs[a, c], pairs[b, c]][right, left] += 1
    assert sum(sum(d.values()) for d in dist.values()) == Q**12
    assert len(dist) == 27
    assert len(dr) == 28 and len(dl) == 212
    for w, d in dl.items():
        annihilator = sum(1 << i for i, t in enumerate(tgt) if al[t] & w == w)
        # A full support bivector with matrix J has inverse -J.
        radical = d - symplectic_rank(annihilator, tgt)
        projected = symplectic_rank(w, tgt)
        assert projected == 4 - d - radical, "projected rank in the high-rank estimate"
    half = {u: symplectic_rank(u, tgt)//2 for u in dl}
    omega = list(product(range(Q), repeat=3))
    zero = {(w, om): projected_zero(w, src, om) for w in dr for om in omega}
    supersets = {v: [w for w in dr if (w & v) == v] for v in dr}
    allpairs = [(p, u) for p in dr for u in dl if dr[p] + 1 == dl[u]]
    assert all((r, s) in set_pairs for set_pairs in [set(allpairs)]
               for counter in dist.values() for r, s in counter)
    checked = 0
    exact = 0

    for tau in product([None, 0, 1, 2], repeat=3):
        raw = Counter()
        for value, hist in dist.items():
            if all(x is None or x == y for x, y in zip(tau, value)):
                raw.update(hist)
        direct = Counter()
        for (r, s), weight in raw.items():
            for w in br[r]:
                for u in bl[s]:
                    direct[w, u] += weight
        freq = [v for v in omega if all(t is not None or x == 0 for t, x in zip(tau, v))]
        vals = [x if x is not None else 0 for x in tau]
        # Twice the real part of the additive character is integral.
        phase = {v: (2 if dot(v, vals) == 0 else -1) for v in freq}
        b = sum(x is not None for x in tau)
        predicted = {}
        for w, rw in dr.items():
            for h in set(half.values()):
                fourier = sum(phase[om] * Q**(2*h if zero[w, om] else 0)
                              for om in freq)
                for u, su in dl.items():
                    if h != half[u]:
                        continue
                    den = 2 * Q**(b + 2*h)
                    num = Q**((4-su)*(3-rw)) * fourier
                    assert direct[w, u] * den == num, "two-sided Fourier containment"
                    predicted[w, u] = num // den
                    checked += 1
        for p, u in allpairs:
            assert sum((-1)**j * Q**(j*(j-1)//2) * predicted[w, u]
                       for w in supersets[p] for j in [dr[w]-dr[p]]) == raw[p, u], \
                   "one inversion gives both exact kernels"
            exact += 1
    print("direct matrices", Q**12, "prescriptions", 4**3,
          "joint moments", checked, "exact pairs", exact)
    full = sum(c for d in dist.values() for (r, s), c in d.items() if dr[r] == 0)
    assert full == prod(Q**4-Q**i for i in range(3))


if __name__ == "__main__":
    census()
