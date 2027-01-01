"""Exact two-path law in dimension four and finite sharpness checks."""
from collections import Counter
from itertools import product
from math import prod
from fractions import Fraction as F
from check import Q, lattice, pair, bits


def representative(v):
    a = next(x for x in v if x)
    return tuple(x * pow(a, -1, Q) % Q for x in v)


def orbits(pts, dim):
    index = {p:i for i,p in enumerate(pts)}
    diagonal = []
    for sig in product((1, 2), repeat=4):
        diagonal.append([1 << index[representative(tuple(a*b % Q for a,b in zip(p, sig)))]
                         for p in pts])
    return {w:min(sum(row[i] for i in bits(w)) for row in diagonal) for w in dim}


def histogram(pairs, proj, orbit, dim):
    # Diagonal rescalings act only on R. Every input model is invariant
    # under them, so aggregation loses no TV distance.
    hist = Counter()
    for (a, b), m in pairs.items():
        partial = proj[a] & proj[b]
        for (c, d), n in pairs.items():
            right = (proj[a[0], b[0], c[0], d[0]] & proj[a[1], b[1], c[1], d[1]]
                     & proj[a[2], b[2], c[2], d[2]] & proj[a[3], b[3], c[3], d[3]])
            left = partial & proj[c] & proj[d]
            assert dim[right] == dim[left]
            hist[orbit[right], left] += m*n
    assert sum(hist.values()) == sum(pairs.values()) ** 2
    return hist


def tv(a, b):
    na, nb = sum(a.values()), sum(b.values())
    return F(sum(abs(nb * a[x] - na * b[x]) for x in a.keys() | b.keys()), 2*na*nb)


def dependence(pairs):
    fail = sum(w for (x,y), w in pairs.items() if x == y or not any(x) or not any(y))
    return 1 - (1 - F(fail, sum(pairs.values())))**2


def frames():
    pts, proj, dim, _ = lattice(4)
    lag = [w for w in dim if dim[w] == 2
           and all(pair(pts[i], pts[j]) == 0 for i in bits(w) for j in bits(w))]
    assert len(lag) == 40
    geometric = Counter()
    for center in lag:
        allowed = [(center & leaf).bit_length() - 1 for leaf in lag
                   if (center & leaf).bit_count() == 1]
        assert len(allowed) == 12
        for i, j in product(allowed, repeat=2):
            geometric[pts[i], pts[j]] += 1
    mask = Counter()
    for x, y in product(pts + [(0,)*4], repeat=2):
        if not pair(x, y):
            mask[x, y] += (2 if any(x) else 1) * (2 if any(y) else 1)
    orbit = orbits(pts, dim)
    geo = histogram(geometric, proj, orbit, dim)
    gram = histogram(mask, proj, orbit, dim)
    uniform = Counter()
    for r in dim:
        for s in dim:
            if dim[r] == dim[s]:
                k = 4 - dim[r]
                uniform[orbit[r], s] += prod(Q**k - Q**i for i in range(k))
    assert sum(uniform.values()) == Q**16
    assert dependence(geometric) == F(7, 16), "geometric coincidence law"
    assert dependence(mask) == 1 - F((Q**4-1)*(Q**3-Q), Q**4+(Q**4-1)*Q**3)**2
    event = [w for w in dim if any(
        x[0] == x[1] == 0 or x[2] == x[3] == 0 for x in (pts[i] for i in bits(w)))]
    iid = 1 - F((Q**4-1)*(Q**4-Q), Q**8)**2
    for h, predicted in [(geo,dependence(geometric)), (gram,dependence(mask)), (uniform,iid)]:
        actual = F(sum(n for (r,s),n in h.items() if r in event), sum(h.values()))
        assert actual == predicted, "kernel witness at two paths"
    print("geometric, masked, independent coincidence", dependence(geometric),
          dependence(mask), iid)
    raw = tv(geo, uniform), tv(gram, uniform), tv(geo, gram)
    print("exact joint TV for geo/iid, mask/iid, geo/mask", *raw)
    print("diagonal orbits of right subspaces", len(set(orbit.values())))
    assert raw == (F(11175657569,27549901440), F(2123487040,10983291147),
                   F(24914567,80353296)), "two-path joint distances"
    return raw



def thresholds():
    cases = 0
    for q, D in product((3, 5, 7, 9), (2, 3, 4, 6, 8, 12, 16, 24, 32, 64)):
        n = 2*D
        # Keep exact isotropic tuple counts by rank, appending one vector.
        w = [1]
        for k in range(1, D+1):
            nxt = [0]*(k+1)
            for r, count in enumerate(w):
                nxt[r] += q**r * count
                nxt[r+1] += (q**(n-r)-q**r) * count
            w = nxt
            if k == 1:
                continue
            ratio = F((q**k-1)//(q-1), q**(n-k+1)-q**(k-1))
            assert F(w[k-1], w[k]) == ratio, "isotropic one-line loss"
            predicted = F(q**(2*(k-1)), q**n)
            assert predicted <= ratio <= 2*predicted, "critical clique transition"
            clique = 1 - F(w[k],sum(w))
            iid = 1 - F(prod(q**n-q**j for j in range(k)), q**(k*n))
            assert clique - iid >= predicted/3
            cases += 1
        if q == 3 and D in (4, 8, 16, 32):
            geo = 1-(1-F(q-1,q**D-1))**D
            zero = 1-F((q**n-1)*(q**(n-1)-q),q**n+(q**n-1)*q**(n-1))**D
            raw = 1-F((q**n-1)*(q**n-q),q**(2*n))**D
            assert abs((geo-raw)*q**D/D - (q-1)) <= F(4*D,q**D), "geometric leading coefficient"
            assert abs((zero-raw)*q**n/D - (q*q-1)) <= F(80*D,q**n), "pairing leading coefficient"
            print("D",D,"scaled geometric and zero-mask gaps",
                  float((geo-raw)*q**D/D),float((zero-raw)*q**n/D))
    print("isotropic rank recurrences", cases)


if __name__ == "__main__":
    thresholds()
    frames()
