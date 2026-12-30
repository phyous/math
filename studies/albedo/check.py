"""Certified rank-integral bounds and independent direct spectrum controls."""
from itertools import permutations
from math import expm1,pi,sin,cos,asin,factorial,fsum
from fractions import Fraction as F

K = 10**19
PI = 31415926535897932384
EPS = 40
W = 3*10**7
N = 80000

def fsin(t):
    """Input and output scaled by K. Uniform error below 40 scaled units."""
    u = total = t
    r = t*t
    for j in range(1,17):
        u = u*r//(K*K*(2*j)*(2*j+1))
        total += u if j%2==0 else -u
    return total

def angle(p):
    lo,hi = 0,pi/2
    for _ in range(44):
        t = (lo+hi)/2
        if 2*t-sin(2*t)<p*pi:
            lo=t
        else:
            hi=t
    return (lo+hi)/2

def pi_check():
    # Alternating atan series, Machin's identity.
    def atan(d):
        return sum(F((-1)**j,d**(2*j+1)*(2*j+1)) for j in range(30))
    a = 16*atan(5)-4*atan(239)
    err = F(16,61*5**61)+F(4,61*239**61)
    assert PI < K*(a-err) < K*(a+err) < PI+1
    assert (22**35)*K<factorial(35)*(7**35)

def table():
    lo = [0]
    hi = [0]
    for j in range(1,N):
        t = int(angle(j/N)*K)
        a,b = t-W,t+W
        assert 0<a<b and 2*b<PI
        assert N*(2*a-fsin(2*a)+EPS)<j*PI
        assert N*(2*b-fsin(2*b)-EPS)>j*(PI+1)
        y = fsin(t)
        lo.append(y-EPS-W)
        hi.append(y+EPS+W)
        assert lo[j]>hi[j-1]
    return lo+[K],hi+[K]

def enclose(lo,hi,k):
    m = k*N//100
    d = N-m
    # 1 - X(p)/X(p+d/N) decreases in p. All divisions round outward.
    high = sum(K - K*lo[i]//hi[i+d] for i in range(m))
    low = sum(K - (K*hi[i]+lo[i+d]-1)//lo[i+d] for i in range(1,m+1))
    return F(low,K*N),F(high,K*N)

def check_bounds():
    pi_check()
    lo,hi=table()
    a,b,c = [enclose(lo,hi,k) for k in (53,54,55)]
    assert a[1]<b[0] and c[1]<b[0]
    lower,upper = b[0],2*b[1]-min(a[0],c[0])
    assert F(1299,10000)<lower<upper<F(13,100)
    print(f"worst absolute Bond-albedo gap in ({float(lower):.9f},"
          f" {float(upper):.9f}), displayed endpoints rounded")
    # Less extreme surfaces. Pair p in [.01,.505] with p+.495
    # and exchange y=0.9 X(p), y'=0.1 X(p+.495).
    start,span = N//100,495*N//1000
    assert 100*lo[start]>28*K  # X(.01) > .28
    # f(r)=1-.9 r-.1/r is concave, so its minimum is at an endpoint.
    # For each interval bracket both ratios independently from the table.
    total = 0
    def loss(x,y):
        return K-(9*K*x+10*y-1)//(10*y)-(K*y+10*x-1)//(10*x)
    for i in range(start,start+span):
        total += min(loss(lo[i],hi[i+span+1]),loss(hi[i+1],lo[i+span]))
    assert F(total,K*N)>F(9,100)
    print(f"albedo restricted to [0.1,0.9], witness gap lower bound {total/(K*N):.6f}"
          " (rounded)")

def finite_controls():
    # Exhaust all 8! permutations without assuming the rank shift.
    n=8
    x=[sin(angle((i+0.5)/n)) for i in range(n)]
    def cost(p):
        return fsum(max(0,1-x[i]/x[j]) for i,j in enumerate(p))/n
    best = max(cost(p) for p in permutations(range(n)))
    shifts = max(cost([(i+h)%n for i in range(n)]) for h in range(n))
    assert abs(best-shifts)<1e-14
    print("best of 40320 rank couplings equaled the best shift")

def spectra():
    # Direct latitude quadrature uniform in angle (not in rank).
    # Split at material boundaries and compare blackbody spectral radiance.
    def curve(part,alpha,nu,tilt,steps=800):
        v=0.
        for j in range(16):
            lam = pi*((j+.5)/16-.5)
            for a,b in part:
                for i in range(steps):
                    t = a+(i+.5)*(b-a)/steps
                    x = sin(t)
                    z = cos(t)
                    mu = x*cos(lam-alpha)*cos(tilt)
                    vis = max(0.,mu+z*sin(tilt))+max(0.,mu-z*sin(tilt))
                    y = (0.9 if a==cut else 0.1 if a==end else 0.5)*x
                    if part is alt:
                        p=(2*t-sin(2*t))/pi
                        if a==cut:
                            y=0.1*sin(angle(p+.495))
                        if a==end:
                            y=0.9*sin(angle(p-.495))
                    flux = (x-y)*cos(lam) if nu==0 else nu**3/expm1(
                        nu/(y*cos(lam))**.25)
                    v+=flux*x*vis*(b-a)/steps
        return v*pi/16
    cut,end = angle(.01),angle(.505)
    base = [(0.,cut),(cut,end),(end,pi/2)]
    alt = list(base)
    diffs = []
    for alpha in (0.,1.7):
        for nu in (0.,.7,2.,7.):
            lhs,rhs = (curve(model,alpha,nu,0) for model in (base,alt))
            diffs.append(abs(1-lhs/rhs))
    offaxis=abs(curve(base,0.,2.,.55)/curve(alt,0.,2.,.55)-1)
    assert max(diffs)<1.e-5 and offaxis>.01
    print(f"angle quadrature max relative spectral gap {max(diffs):.2g},"
          f" off-axis control {offaxis:.3%}")

if __name__=="__main__":
    check_bounds()
    finite_controls()
    spectra()
