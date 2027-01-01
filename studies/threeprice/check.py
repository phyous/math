"""Exact tests for the shared-index block, dual estimate and integer schedule.

No dependencies outside the Python standard library. The near-tight example
is for a relaxation of the metric inequalities. It need not come from a
spectral point. The block test uses rational, not floating-point, evaluation.
"""
from fractions import Fraction as Q
from itertools import product
from math import isqrt


def interpolate(prime):
    """Weights carrying evaluations back to coefficients mod x^prime - 1."""
    n = 2 * prime - 1
    weights = []
    for f in range(n):
        poly = [Q(1)]
        for g in range(n):
            if g == f:
                continue
            new = [Q(0)] * (len(poly) + 1)
            for i, a in enumerate(poly):
                new[i] -= g * a / (f - g)
                new[i + 1] += a / (f - g)
            poly = new
        weights.append([sum(poly[i::prime]) for i in range(prime)])
    return weights


def block():
    # Two coordinates, unequal radices, and repeated headers.
    V = list(product(range(3), range(2)))
    freq = list(product(range(5), range(3)))
    P, I, J, K, O = map(range, (3, 4, 2, 3, 2))
    header = (0, 0, 1, 2)
    wx, wy = interpolate(3), interpolate(2)
    decode = {(x, f): wx[f[0]][x[0]] * wy[f[1]][x[1]]
              for x in V for f in freq}
    ev = {(x, f): f[0]**x[0] * f[1]**x[1] for x in V for f in freq}

    def plus(x, y):
        return (x[0] + y[0]) % 3, (x[1] + y[1]) % 2

    for x, y, z in product(V, repeat=3):
        assert sum(ev[x, f] * ev[y, f] * decode[z, f]
                   for f in freq) == int(plus(x, y) == z)

    def g(i, o, j, k, z):
        seed = 41*i + 13*o + 53*j + 19*k + 37*z[0] + 17*z[1]
        return (seed**3 + 31*seed + 11) % 97 - 48

    entries = {}
    for f, i, o, j, k in product(freq, I, O, J, K):
        entries[f, i, o, j, k] = sum(
            g(i, o, j, k, z) * decode[z, f] for z in V)

    def shared(a, c, b):
        f, i, j = a
        o = c[1]
        return entries[f, i, o, j, b[1]] if c[0] == i and b[0] == f else 0

    # Compute precomposition independently by applying the two input maps.
    left = {(p, j, x): [((f, i, j), ev[x, f]) for f in freq for i in I
                        if p == header[i] and ev[x, f]]
            for p, j, x in product(P, J, V)}
    right = {(k, y): [((f, k), ev[y, f]) for f in freq if ev[y, f]]
             for k, y in product(K, V)}
    comparisons = 0
    for (p, j, x), source in left.items():
        for (k, y), target in right.items():
            for i, o in product(I, O):
                actual = sum(r * shared(a, (i, o), b) * s
                             for a, r in source for b, s in target)
                expected = int(p == header[i]) * g(i, o, j, k, plus(x, y))
                assert actual == expected
                comparisons += 1
    # A masked-out coefficient can be nonzero if either matching rule is removed.
    assert entries[(0, 0), 0, 0, 0, 0]
    a = ((0, 0), 0, 0)
    assert not shared(a, (1, 0), ((0, 0), 0))
    assert not shared(a, (0, 0), ((0, 1), 0))
    print("Rational block identity:", comparisons, "basis coefficients")
    assert comparisons == 5184


def upper_root(x, base=10**23):
    y = isqrt(x.numerator * base**2 // x.denominator)
    return Q(y + 1, base)


def envelope():
    # Independent test of the small gap left by the rational price certificate.
    X = Q("1.247186875808")
    Z = Q("1.678953477768000100")
    f, i = Q(".312006854872"), Q(".1814770310005")
    u, v, w = X-f-i, X-f, Z-i
    H = Q("1.354967698684")
    p, q, step = Q(".100742231642305"), i, Q(".177311666244484")
    g, h = Q(".869080599110697"), Q("1.495670057800279")
    vp, wp = Q(".773178401331872"), Q("1.320407374793367")
    assert v*v - 2*g*step + step**2 <= vp**2
    assert w*w - 2*h*step + step**2 <= wp**2
    assert (v*v+w*w-u*u-2*g*h)**2 < 4*(v*v-g*g)*(w*w-h*h)
    assert step > 0 and min(g, h) > step+Q(1, 2) and g < v and h < w
    assert H >= 1 and H**2 < 2

    def side(a, b, c):
        # Derivative of (ab+bc+ca)^2/(4abc) in its first argument.
        return ((b+c)**2 - (b*c/a)**2)/(4*b*c)

    shrink = 1 - Q(1, 10**13)
    r, s, t = [shrink * Q(e) for e in (
        ".85022830408506811", ".10148952171188687", ".10600552192190650")]
    x, y, z = [shrink * d for d in (
        side(p, q, step), side(q, p, step), side(step, p, q))]
    x = min(x, s+t)
    assert 4*x*y*z <= 2*(x*y+y*z+z*x)-x*x-y*y-z*z
    assert p*x+q*y+step*z <= (p*q+p*step+q*step)**2/(4*p*q*step)
    assert max(x, y, z) <= 1
    total = Q(0)
    for A, B, edge, k in [(r, s, y, H), (r, t, z, H), (s, t, x, 2-H**2)]:
        assert abs(A-B) <= edge <= A+B
        square = A*A+B*B+k*A*B
        assert square <= edge**2
        total += upper_root(square)
    assert total <= 2
    raw = u*s+v*t+w*r+f*x+i*y
    changed = u*s+vp*t+wp*r+step*z+f*x+i*y
    limit = Q("1.684940679224999700")
    assert raw >= changed and 0 < limit-changed < Q(2, 10**11)
    print("Relaxed price sample: %.14f, gap %.3g" % (changed, limit-changed))
    print("Using the unshifted price here would exceed the certificate by %.8f"
          % (raw-limit))


def ledger():
    unit = 10**18
    strip = 10**6
    front = 247186875806000000
    tail = 129639958131000000
    low = 376826833937000000
    keep = 999999999996000000
    X = 1247186875808000000

    def out(b):
        return 1493534114975000000 + strip*(b+3) + 100

    def costs(b, core):
        lo = strip*b-1
        main = core + tail + strip + 100
        check1 = 1870360042009000000 + 110 + low + strip - front - lo
        check2 = 2247186875946000000 + 110 + low + 2*strip - 2*front - tail - lo
        return main, check1, check2

    def gross(b, core):
        return Q(max(costs(b, core)) + 9*strip, keep)

    def dense(b):
        return isqrt((4*X**4)//(4*X**2-out(b)**2)) + 1

    past = 184621453159
    old = Q(907689273500071267, 500000000000000000)
    assert dense(past) == 1685738588851880918
    oldcost = gross(past, dense(past))
    assert oldcost < old
    for b in [past-1, past+1]:
        assert oldcost < gross(b, dense(b))

    b = 185419362790
    core = 1684940679225000000
    new = Q(9072903187, 5000000000)
    assert out(b) == 1678953477768000100
    assert out(b) - 362954062001000000 == 1315999415767000100
    assert 624013709744000000 + 362954062001000000 + 260219104063000000 == X
    assert 624013709744000000 + 623173166063000000 <= X
    assert costs(b, core) == (
        1814580637357000100, 1814580637351000111, 1814580637352000111)
    assert gross(b, core) < Q(1814580637390000000, unit) < new < old
    assert Q(1814633, 1000000) - new == Q(".0000523626")
    assert gross(b, dense(b)) > old
    assert gross(past, core) > new + Q(79, 100000)
    assert 4*1376827000000000000**2 < 3*1623174696277073103**2
    print("Three rate numerators over 10^18:", *costs(b, core))
    print("New time exponent:", new)
    print("Decrease over the earlier board claim:", old-new)


if __name__ == "__main__":
    block()
    envelope()
    ledger()
