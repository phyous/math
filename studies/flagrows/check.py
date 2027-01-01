"""Directed rational certificate for the root in Signed flags for shared rows.

Independent, standard library. Python 3.10+. No optimized mode.
The six numerical families below are Bebel's (as carried in the cited
APSP proof, M39 and M119). This file does not verify the child theorem.
"""

from fractions import Fraction as Q
from math import isqrt
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Enable assertions to run the certificate")

GOAL = Q(28490655, 10000000)
# p, K, y, t, f, c
RATE = ".33109801953 .18016348038 .00304768512 .01003268562 .01454924915 .98996731436"
F = [(735, ".00130274286"), (1535, ".00522878922"), (4095, ".00742299465")]
O = [(83, ".05763843533"), (107, ".00714674933"),
     (151, ".04400605352"), (427, ".00462512811")]
RHO = Q(".23")
POWERS = ".75638038784 .68137836776 .68137836776"
FTILT = "1 1.21809951 1.48408552"
OTILT = ("1 1.39475724 1.39475387 1.95471633",
         "1 1.35024937 1.35029404 1.83034942",
         "1 1.35024937 1.35029404 1.83034942")
MOVE = ".37934530268 .09812031235 .08456564720 .04035975454"
# charged upper limit, left and right anchors, orders, savings
FAMILIES = [
    ".03105 0 .03105 .320215 .317146 .1456120170241 .1598006063248",
    ".04455 .03105 .04455 .315528 .315728 .1598011177102 .1659700730872",
    ".094575 .04455 .094575 .3094 .3165 .1659722760627 .1888944859551",
    ".204899697 .094575 .205446 .305875 .29797 .1888324928119 .2394925821092",
    ".285937 .204878 .285937 .32082 .32082 .2392281765401 .2944600256525",
    ".316 .285937 .316 .32082 .32082 .2944602303584 .3164177172389",
]
NU = Q(".00528")
J = Q(".002995") / Q(".997005")
POSITIONS = 13
SCALE = 10 ** 30


def parse(s):
    return tuple(map(Q, s.split()))


def up(x):
    return Q(-((-x * SCALE) // 1), SCALE)


def sqroot_up(x):
    assert x >= 0
    return Q(1 + isqrt((x * SCALE * SCALE) // 1), SCALE)


def series(x):
    """For x in [1,2], lower, upper enclosures for log_e x."""
    assert 1 <= x <= 2
    t = (x-1) / (x+1)
    f = Q(0)
    for j in range(89, 0, -2):
        f = t*t*f + Q(2, j)
    a = f*t
    return a, a + 2*t**91 / (91*(1-t*t))


LN2A, LN2B = series(Q(2))


def lb(x):
    """Lower log_2 x. The input is positive and rational."""
    assert x > 0
    x = -up(-x)
    e = x.numerator.bit_length() - x.denominator.bit_length()
    if x < Q(2)**e:
        e -= 1
    return e - up(-series(x / Q(2)**e)[0] / LN2B)


@lru_cache(None)
def exp_upper(power):
    """Upper 2^(-power * i) by lower Taylor polynomial for exp(x)."""
    assert 0 < power < 1
    t = power * LN2A
    a = Q(1)
    for j in range(32, 0, -1):
        a = 1 + t*a/j
    w = up(1 / a)
    return tuple(up(w**i) for i in range(POSITIONS + 1))


def masses(sites):
    total = sum(Q(m) for _, m in sites)
    src = sum(k.bit_count()*Q(m) for k, m in sites)
    fixed = lb(Q(POSITIONS, 1) / (1 + (POSITIONS-1)*Q(2)**(1-POSITIONS)))
    return src, POSITIONS*total-src, fixed*total


def score(sites, power, tilt):
    """Common and independent frame exponents, both lower."""
    z = exp_upper(power)
    length = POSITIONS
    total = sum(Q(m) for _, m in sites)
    common = Q(0)
    separate = Q(0)
    if tilt is not None:
        tilt = parse(tilt)
        assert len(tilt) == len(sites) and min(tilt) > 0
    for i, (mask, m) in enumerate(sites):
        assert 0 < mask < (1 << length) and Q(m) > 0
        a = {r for r in range(length) if mask >> r & 1}
        u = sum(z[len({(r+h) % length for r in a} - a)] for h in range(length))
        common += Q(m)*lb(length/u)
        if tilt is None:
            continue
        w = Q(0)
        for j, (other, b) in enumerate(sites):
            donor = {r for r in range(length) if other >> r & 1}
            # A uniform affine permutation is shared by the donor positions.
            h = sum(z[len({(v*r+w0) % length for r in donor} - a)]
                    for v in range(1, length)
                    for w0 in range(length)) / (length*(length-1))
            w += Q(b)*tilt[j]*h
        separate += Q(m)*lb(tilt[i]*total/w)
    return common, separate


def price(l, w, r, m, d):
    """Triangle displacement, then two transfers and acute radial estimate."""
    assert 0 < d < min(r, m) and r <= l and 0 < m <= w
    a, b, c = (m+r-d)/2, m/2, (r+d)/2
    h, k, e, f = parse(MOVE)
    assert min(h, k, e, f) > 0
    u = (a*a+c*c-b*b)/(2*a)
    v = sqroot_up(c*c-u*u)
    assert v-Q(1, SCALE) >= k
    # norm of residual vectors to endpoints of the fixed length-b edge
    ra = sqroot_up((a-h)**2+k*k)
    rc = sqroot_up((u-h)**2+(v-k)**2)
    travel = sqroot_up(h*h+k*k)
    radial = ra+f, b+e+f, rc+e
    edge = 1-e, l-c+travel, w-b-f
    assert min(radial) > 0 and min(edge) > 0
    A, B, C = sorted(radial)
    assert C*C < A*A+B*B, "nonacute radial data"
    per = A+B+C
    disc = per*(per-2*A)*(per-2*B)*(per-2*C)
    assert disc > 0
    r_cost = sqroot_up(4*A*A*B*B*C*C/disc)
    x, y, z = sorted(edge)
    e_cost = y+z+max(Q(0), x*(y+z)-y*z)**2/(4*x*y*z)
    print("radial", *(fmt(q) for q in radial), "charge", fmt(r_cost))
    print("edges ", *(fmt(q) for q in edge), "charge", fmt(e_cost))
    bound = r_cost+e_cost
    assert max(l+1, w+1, l+w-d) <= bound, "rank budget smaller than an allocated leg"
    return bound


def endpoints(c, p):
    stop = Q(0)
    out = []
    for i, row in enumerate(FAMILIES, start=1):
        end, x0, x1, w0, w1, d0, d1 = parse(row)
        assert 0 <= x0 <= stop < end <= x1 <= Q(".316"), "uncovered child interval"
        assert 0 < max(w0, w1)*c < p, "order does not divide root modulus"
        for x in (stop, end):
            a = (x-x0)/(x1-x0)
            w = w0+a*(w1-w0)
            d = d0+a*(d1-d0)
            assert 0 < d <= w
            # Auxiliary work per child tile. Let R=1-x, I=1-ν-x, J'=1+J.
            # Per tile E construction charges R+I+x, L and T use R+J', I+J'.
            assert max(2-NU-x, 2+J-x) < 3+J-NU-x-d
            out.append((x, d))
        stop = end
    assert stop == Q(".316")
    return out + [(stop, stop)]


def fmt(x):
    # Truncation for printing only.
    n = (x*10**13)//1
    return f"{n//10**13}.{n%10**13:013}"


def run():
    # Pinned M39.lean, lines 4019–4025. Rates cancel at the root,
    # but changing them can exceed the recognized child capacities.
    assert NU == Q(33,6250) and J == Q(599,199401), "imported child dimensions"
    p, K, y, t, f, c = parse(RATE)
    Z = K-y-t-f
    D = RHO-Z
    fs, ft, fi = masses(F)
    os, ot, oi = masses(O)
    assert min(y, t, f, Z, D, c) > 0
    assert 0 < p < Q(1, 3)
    assert p/c < Q(".34")
    assert fi > f and oi > RHO, "insufficient free-word rate"
    assert fs+os < 1-p-y and ft+ot < 1-t, "physical word overflow"
    assert 1-t > c and 1-y > c*(1-NU) and c*(1+J) < 1, "negative stable-bit cut"
    assert (1-t-c)+(1-y-c*(1-NU))+(1-c*(1+J))+c*(3+J-NU) == 3-t-y
    B = 1-p-y-f+ft-os
    l, w, r, m, d = 1-t+os-ft-Z, p+os+y+f, ot+os-Z, os+y+f, os-Z-t
    assert 0 < B and 0 < d-D and f <= fs and w <= 1
    assert B+p+1+l == 3-K and m-d == K and w-m == p
    print("axes  ", *(fmt(q) for q in (l,w,r,m,d)))
    bills = {}
    bills["product"] = B+p+price(l, w, r, m, d)
    bills["visits"] = 3-p+K
    assert bills["product"] < GOAL, "sparse product ceiling"
    assert bills["visits"] < GOAL, "visit and inverse-list ceiling"
    # Normalized expectation enumerates tuples and phase choices separately.
    bills["small"] = max(Q(9,4)+4*p/3, 3-p, 2-p, Q(9,4)+p,
                         2+p+K, K+D+2*y+t, 2+K, 2+K+D)
    assert bills["small"] < GOAL, "outer or preprocessing ceiling"
    ends = endpoints(c, p)
    for i, power in enumerate(parse(POWERS)):
        jo, so = score(O, power, OTILT[i])
        if i == 0:
            _, sf = score(F, power, FTILT)
            h = sf+min(so, y+t+min(jo, RHO+f))
            gain = h-K
        elif i == 1:
            jf, _ = score(F, power, None)
            h = jf+y+min(so, t+min(jo, RHO+f))
            gain = h-K
        else:
            assert i == 2
            h = min(so, t+min(jo, RHO))
            gain = h-Z-t
        costs = [3-gain-c*(d0-power*x) for x, d0 in ends]
        print("class", i+1, "H", fmt(h), "G", fmt(gain),
              "first active endpoint", fmt(ends[costs.index(max(costs))][0]))
        assert len(costs) == 13 and max(costs) < GOAL, "correction ceiling"
        bills["tuples"+str(i+1)] = max(costs)
    assert len(bills) == 6
    for key, b in bills.items():
        print(key, fmt(b))
    assert max(bills.values()) < GOAL and GOAL == Q("2.8490655"), "headline bound"
    # Two-sided reproduction of the six computed upper bounds, independent
    # of the one-sided theorem. No runtime lower bounds are implied.
    digits = dict(product=28490654608138, visits=28490654608500,
                  small=26914640260400, tuples1=28490654609246,
                  tuples2=28490654609164, tuples3=28490654609028)
    for k, expected in digits.items():
        assert expected <= bills[k]*10**13 < expected+1, "reported majorant "+k
    print("strict margin at least", fmt(GOAL-max(bills.values())))
    return bills


if __name__ == '__main__':
    run()
