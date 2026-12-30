"""Exact blind reconstruction from Gaussian-rational samples, plus numerical controls."""
from fractions import Fraction as F
from cmath import exp
from math import cos, sin, pi, sqrt


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def scale(a, s):
    return a[0]*s, a[1]*s


def mul(a, b):
    return a[0]*b[0]-a[1]*b[1], a[1]*b[0]+a[0]*b[1]


def solve(aug):
    # Full elimination, rejecting rank-deficient cases.
    n = len(aug)
    for j in range(n):
        k = next(i for i in range(j,n) if aug[i][j])
        aug[j], aug[k] = aug[k], aug[j]
        aug[j] = [x / aug[j][j] for x in aug[j]]
        for i in range(n):
            if i != j:
                aug[i] = [x-aug[i][j]*v for x,v in zip(aug[i],aug[j])]
    return [row[-1] for row in aug]


def synth(layers):
    n = sum(d for _,d in layers)
    for j in range(1,n+1):
        t = F(j,n+1)
        z = (1-t*t)/(1+t*t), -2*t/(1+t*t)
        one = F(1), F(0)
        powers = [one]
        for _ in range(n):
            powers.append(mul(powers[-1],z))
        x, y = one, (F(0),F(0))
        for a,d in layers:
            u = scale(add(x,scale(y,a)),F(1,1+a*a))
            v = mul(powers[d],scale(add(y,scale(x,-a)),F(1,1+a*a)))
            x, y = add(u,scale(v,-a)), add(scale(u,a),v)
        # Multiply by arbitrary nonzero, unknown scalar at each frequency.
        wavelet = F(2-j,7), F(j*j,13)
        yield powers, mul(x,wavelet), mul(y,wavelet)


def blind(samples):
    aug = []
    for powers,x,y in samples:
        # y*[1+sum A_i (z^i-1)] - x*[sum B_i (z^i-1)] = 0
        a = [add(v,(-1,0)) for v in powers[1:]]
        row = [mul(y,q) for q in a]+[scale(mul(x,q),-1) for q in a]+[scale(y,-1)]
        for k in range(2):
            aug.append([q[k] for q in row])
    n = len(aug)//2
    sol = solve(aug)
    poly = [(1-sum(sol[:n]),-sum(sol[n:]))]+list(zip(sol[:n],sol[n:]))
    out = []
    while len(poly)>1:
        x,y = poly[0]
        assert x
        a = y/x
        fast = [(x+a*y)/(1+a*a) for x,y in poly]
        slow = [(y-a*x)/(1+a*a) for x,y in poly]
        d = next(i for i,q in enumerate(slow) if q)
        assert d and all(q==0 for q in fast[-d:])
        poly = [(p-a*q,a*p+q) for p,q in zip(fast[:-d],slow[d:])]
        out.append((a,d))
    assert poly == [(1,0)]
    return out[::-1]


def wave(stack, w):
    x,y = 1.,0.
    for theta,d in stack:
        c, s = cos(theta),sin(theta)
        f = c*x+s*y
        g = (-s*x+c*y)*exp(-1j*w*d)
        x,y = c*f-s*g,s*f+c*g
    return x,y


def gap(a,b,w):
    x,y = wave(a,w)
    u,v = wave(b,w)
    return abs(x*v-y*u)


def run():
    for layers in [[(1,7)],[(2,1),(1,2),(-3,3),(2,1)],
                   [(2,2),(-2,1),(3,1),(-1,1),(2,2)],
                   [(1,1),(2,1),(-2,1),(3,1),(-1,1),(-3,1),(2,1)]]:
        result = blind(synth(layers))
        assert result == layers
        print("exact recovery", [(int(s),d) for s,d in result])
    n = 7
    a, b = [(pi/4,n)], [(-pi/4,n)]
    false = max(gap(a,b,j*pi/n) for j in range(1,n))
    true = gap(a,b,pi/(2*n))
    assert false < 4e-15 and true>.99999
    print(f"six-frequency alias {false:.2g}  intervening gap {true:.5f}")
    c = [(.27,2),(-.48,3),(1.02,2)]
    d = [(.4,3),(.52,1),(-.23,2)]
    discrete = 2*sum(gap(c,d,2*pi*j/(2*n+1))**2 for j in range(1,n+1))/(2*n+1)
    dense = sum(gap(c,d,2*pi*j/5000)**2 for j in range(5000))/5000
    assert abs(discrete-dense)<1e-12
    print(f"mean square {discrete:.9f}  quadrature difference {abs(discrete-dense):.2g}")
    # Independent off-grid check: the normalized projector is a sum
    # of frequencies ± combinations of the delays. Show transparent
    # input layer and near-degeneracy across a broadband sweep.
    e = [(.73,sqrt(3)),(-.5,sqrt(2))]
    f = [(0.,.87)] + e
    g = [(1e-7,.87)] + e
    band = [j*.01 for j in range(1000)]
    assert max(gap(e,f,w) for w in band) < 1e-14
    r = max(gap(e,g,w) for w in band)
    assert 1.99e-7 < r < 2.01e-7
    print(f"near-aligned extra layer maximum gap {r:.5g}")


if __name__=="__main__":
    run()
