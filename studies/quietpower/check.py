"""Rational enclosures and finite transmission tests, Python 3.10+."""
from fractions import Fraction as Q
from itertools import product
from math import exp, log1p, tanh
from random import Random


def bisect(f, l, r, steps=72):
    """For a function with a unique crossing from negative to positive."""
    assert f(l) < 0 < f(r)
    for _ in range(steps):
        m = (l+r)/2
        if f(m) > 0:
            r = m
        else:
            l = m
    return l, r


def floor(n):
    # R = 2+1/n. For rational n, use z = exp(-2x/(numerator+denominator)).
    h, k = n.numerator, n.denominator
    a = Q(2*h, h+k)

    def neg_slope(z):
        w, p, q = z**(h+k), z**h, z**(2*h+k)
        return 4*w/(1-w)**2 - a*p/(1+p)**2 + (a+2)*q/(1+q)**2

    l, r = bisect(neg_slope, Q(1, 128), Q(127, 128))
    def up(z):
        w, q = z**(h+k), z**(2*h+k)
        return 1 + 2*w/(1-w) + q/(1+q)
    def down(z):
        return z**h/(1+z**h)
    return up(l)-down(r), up(r)-down(l)


def exp_bounds(x):
    assert 0 <= x <= 2
    t = partial = Q(1)
    for i in range(1, 22):
        t *= x/i
        partial += t
    # Next term and geometric tail with ratio at most 1/11.
    return partial, partial+t*x/22*Q(11, 10)


def log1p_bounds(x):
    assert 0 < x < 1
    z = sum((-1)**(i+1)*x**i/i for i in range(1, 24))
    return z-x**24/24, z


def reference_power():
    # Root of b f(b) - log(1+exp(-b)). Check its isolating interval.
    l, r = Q(11445544, 10**7), Q(11445545, 10**7)
    el, er = exp_bounds(l), exp_bounds(r)
    low = log1p_bounds(1/er[1])[0]
    high = log1p_bounds(1/el[0])[1]
    assert l/(1+el[0]) < log1p_bounds(1/el[1])[0]
    assert r/(1+er[1]) > log1p_bounds(1/er[0])[1]
    return l*low, r*high


def power(n):
    elo, ehi = exp_bounds(Q(1))
    scale = Q(2*n+1, (n+1)**2)
    t0 = Q(2*n+1, 4*n)**n
    tlo, thi = t0/ehi, t0/elo
    return (scale*tlo * (1/(1+thi)-thi/4)/(1+thi)**(2*n),
            scale*thi)


def numerical():
    # Direct Landauer bins at positive bias. Compare all partly transmitting
    # filters with the lower convex hull from ordering forward bins by cost.
    a, b = 1.0, .25
    def data(x):
        p, q = (1/(1+exp(b+s*x)) for s in (a,a+2))
        return (x, p-q, p*(1-p)+q*(1-q))
    bins = list(map(data, (-1.2, -.35, .25, .5, .9, 1.7, 2.4, 4.6, 8.)))
    forward = sorted((c/j, j) for x,j,c in bins if j > 0)
    def mincost(i):
        val = 0.
        for ratio, j in forward:
            z = min(i, j)
            val += ratio*z
            i -= z
        assert i < 1e-12
        return val
    q = 0
    for row in product((0., .5, 1.), repeat=len(bins)):
        current = sum(w*j for w,(_,j,c) in zip(row,bins))
        if current < 1e-12:
            continue
        noise = sum(w*(c+(1-w)*j*j) for w,(_,j,c) in zip(row,bins))
        assert noise >= mincost(current)-2e-14
        q += 1
    print('finite positive-current transmissions checked', q)
    # Use the direct occupation formula to test the clipped tangent bound,
    # including backward-current levels with centers below the crossing.
    rng = Random(315)
    for _ in range(3000):
        a, b = rng.uniform(.1, 5.),rng.uniform(.01,2.)
        x0 = rng.uniform(.1,9.)
        def slope(x):
            p,q = (1/(1+exp(b+s*x)) for s in (a,a+2))
            w = exp(-2*x)
            return -4*w/(1-w)**2+a*p*(1-p)-(a+2)*q*(1-q)
        if slope(x0) > 0:
            x0 = bisect(slope, .001, x0)[0]
        x,j,c = data(x0)
        m = min(0., slope(x0))
        for x1 in (-4., -1., -.1, .0001, x0*.8, x0*1.2, 3., 20.):
            _,jj,cc = data(x1)
            assert cc >= (c/j+m*(x1-x0))*jj - 1e-13
    # At fixed entropy per particle X=4 and with a=1,b=.25, the
    # narrow-filter cost at X is strictly beaten by a two-filter mixture.
    a,b = 1.,.25
    def cost(x):
        return 1/tanh(x)-data(x)[1]
    def dy(x):
        p,q = (1/(1+exp(b+s*x)) for s in (a,a+2))
        w = exp(-2*x)
        return -4*w/(1-w)**2+a*p*(1-p)-(a+2)*q*(1-q)
    u = bisect(dy,.01,6.)[0]
    prev = cost(4.)
    for v in [8., 16., 32., 64., 128.]:
        t = (4-u)/(v-u)
        assert abs((1-t)*u+t*v-4)<1e-13
        mix = (1-t)*cost(u)+t*cost(v)
        assert cost(u) < mix < prev
        prev = mix
    print('two narrow filters at X=4',cost(4.),prev,cost(u))
    # Integrate an actual transmitting tail at R=2.1 and b=1/11.
    # The primitive is independently checked by composite midpoint sums.
    a,b = 20/11,1/11
    def excess(x):
        z,y = (exp(-b-s*x) for s in (a,a+2))
        return ((z/(1+z)-log1p(z))/a+(y/(1+y)+log1p(y))/(a+2))
    onset = bisect(lambda t:-excess(t), .1,8.)[0]+.001
    dx = 1e-4
    i,w = 0.,0.
    for k in range(180000):
        _,j,c = data(onset+(k+.5)*dx)
        i += dx*j
        w += dx*c
    p = a*(a+2)/2*b*i
    assert w < i and abs(w-i-excess(onset)) < 1e-15
    assert .0001003 < p < .0001016
    print('strict F<1 example',onset,p,w/i)


if __name__=='__main__':
    for R in (Q(41,20), Q(21,10), Q(11,5), Q(5,2), 3, 4, 10, 100):
        lo, hi = floor(Q(1)/(R-2))
        assert 0 < hi-lo < Q(1,10**16)
        print('R, F infimum, deficit',float(R), float(lo), float(1-hi))
        if R == Q(21,10):
            assert Q('0.99996603290') < lo < hi < Q('0.99996603291')
    ref0, ref1 = reference_power()
    assert Q('.3163466') < ref0 < ref1 < Q('.3163468')
    for n in (5, 10, 20, 50):
        lo, hi = power(n)
        print('n, quiet power, fraction of all power',
              n,float(lo),float(hi),float(lo/ref1),float(hi/ref0))
        if n==10:
            assert Q('.0003170') < lo/ref1 < hi/ref0 < Q('.0003211')
    numerical()
