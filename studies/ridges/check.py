"""Exact bounds and a finite secondary-pattern stress test. Python 3.9+."""
from fractions import Fraction as Q
from math import exp, log, hypot
from itertools import product
from functools import lru_cache

@lru_cache(None)
def e(x):
    """Two-sided rational bounds for exp(x), via positive series and reciprocals."""
    x = Q(x)
    if x < 0:
        a,b = e(-x)
        return 1/b,1/a
    assert x<40
    s = t = Q(1)
    for j in range(1,77):
        t *= x/j
        s += t
    return s, s+t*x/(77-x)

def H(t):
    t=Q(t)
    assert t>=0
    a,b=e(-t*t/2)
    return t*a,t*b

def P(t):
    t=Q(t)
    a,b=e(-t*t/2)
    return tuple(sorted(((1-t*t)*a,(1-t*t)*b)))

def tails(t):
    t=Q(t)
    return (1+t*t)*e(-t*t/2)[1]*Q(100,99)

def certify():
    L=Q('4.96')
    v=Q('.55')
    # For t>=3.9, ratio of consecutive tail envelopes at spacing L
    # is at most (1+L/t)^2 exp(-t L - L²/2).
    x=Q('3.9')
    assert (1+L/x)**2*e(-x*L-L*L/2)[1]<Q(1,100)
    assert tails('6.3')<Q('1.1e-7')
    assert (2*L-Q('2.83')*33/32-Q('.04'))/Q('1.1')>Q('6.3')
    assert tails('6.7')<Q(1,10**8)
    assert 2*tails('4.9')/v<Q('.001')
    assert H('.01')[0]>Q('.009')
    assert P(Q('.01')/v)[0]>Q('.99')
    assert tails('5.9')<Q('.000002')
    assert tails('3.97')<Q('.007')
    assert P('.981')[0]>Q('.023')
    assert P('.953')[0]>Q('.05')
    assert P(L/6)[0]>Q('.21')
    for w in [v,Q(1)]:
        assert 2*(-P(L/(2*w))[0]+tails('6.7'))/w < Q('.48')
    def compare(x):
        y=(L/2-x)/2
        a,b,c=H(x/v),H(y),H(L-y)
        return (a[0]-b[1]+c[0],a[1]-b[0]+c[1])
    first,last=compare(Q('.518')),compare(Q('.524'))
    assert first[1]<Q('-.00039') and last[0]>Q('.00033')
    print("Periodic derivative changes sign",float(first[1]),float(last[0]))
    # The following prove the uniform secondary chart bounds.
    assert e(Q('.69'))[1]<2<e(Q('.70'))[0]
    assert Q('.978')**32*2<1<Q('.979')**32*2
    assert Q('1.022')**32>2
    a=Q('1.1')
    d0,d1=Q('2.83')*31/32,Q('2.83')*33/32
    T=Q('.995')
    t=Q('.001')
    assert (d0-a*T)/2>Q('.82') and (d1-a*T)/2<T
    assert (d0-2*T)/a>0 and (d1-2*T)/a<T
    assert P(T+t)[0]>Q('.004')
    assert P('.82')[1]<Q('.24')
    assert Q('.978')*Q('.69')*H(T)[0] > Q('1.415')*Q('.24')
    low=Q('.978')*H(T)[0]-H((d0-a*T)/2)[1]
    high=H(T)[0]-Q('1.022')*H((d1-2*T)/a)[1]
    assert low>Q('.006') and high>Q('.002')
    print("Central face margins",float(low),float(high))
    x,y=Q('.08'),Q('.33')
    assert (d0-2*y)/a>Q('1.89')
    lower=Q('.978')*H((d1-2*x)/a)[0]-H(x)[1]
    upper=H(y)[0]-Q('.979')*H((d0-2*y)/a)[1]
    curv=P(y+t)[0]+2*Q('1.022')*P('1.89')[0]/a
    assert lower>Q('.01') and upper>Q('.003') and curv>Q('.03')
    print("Middle face margins and curvature",float(lower),float(upper),float(curv))
    R=Q('.16')
    assert d0-(1+a)*R>Q('2.4')
    assert Q('.978')*H(R)[0]-H('2.4')[1]>Q('.019')
    assert H(d1)[0]>Q('.04')
    assert Q('.978')*P(R)[0]+(1+a*a)*P('2.4')[0]>Q('.3')
    assert 2*L-Q('2.83')*Q('1.05')-(1+a)*Q('.02')>Q('6.7')
    # If the rising envelope were omitted the lower central sign would fail.
    assert H((d0-a*T)/2)[0]>Q('.5')*H(T)[1]
    assert Q(32,4)/(18*16)**2 == Q(1,10368)
    assert 2*Q(11,14)/((8*3)**2*72*16)==Q(11,4644864)
    for r in range(4,205,4):
        I=range(-r//2,r//2)
        J=range(-r//4,r//4)
        count=sum((i+j)%2==0 and (i+j)//2 in J for i,j in product(I,I))
        assert 8*count==3*r*r
        assert count-len(J)*(len(J)-1)//2==(r*r+r)//4

def finite(r):
    """Retain all terms and the spatial variation of the longitudinal envelope."""
    L=9.92
    B=16*r*L
    g=1.415
    I=range(-r//2,r//2)
    J=range(-r//4,r//4)
    # Variables x and y=B(z-1) avoid scaling the Newton steps by B.
    def calc(x,y):
        vals=[0.]*5
        for hlist,s,offset,width,amp,logSlope in [
                (I,1,0,1,1,0),(I,-1,0,1,1,0),
                (J,g/B,g,.55,1.1,log(2)/B)]:
            for i in hlist:
                u=(x-s*y-offset-i*L)/width
                t=amp*exp(-u*u/2+logSlope*y)
                dx=-u/width
                dy=s*u/width+logSlope
                vals[0]+=t*dx
                vals[1]+=t*dy
                vals[2]+=t*(dx*dx-1/width**2)
                vals[3]+=t*(dx*dy+s/width**2)
                vals[4]+=t*(dy*dy-(s/width)**2)
        return vals
    roots=[]
    def solve(x,y):
        for _ in range(24):
            p,q,a,b,c=calc(x,y)
            det=a*c-b*b
            if hypot(p,q)<1e-10:break
            x-=(c*p-b*q)/det
            y-=(a*q-b*p)/det
        assert hypot(p,q)<1e-9 and a<0 and det>0
        assert all(hypot(u-x,v-y)>1e-3 for u,v,e in roots)
        roots.append((x,y,(-a-c-hypot(a-c,2*b))/2))
    for i,j in product(I,I):
        matched=(i+j)%2==0 and (i+j)//2 in J
        x,y=L*(i+j)/2,L*(j-i)/2
        if matched:
            D=2*g*(1+y/B)
            solve(x+D/3.1,y)
            solve(x+.18,y)
        else:
            solve(x,y)
    for sign in (1,-1):
        for i,h in product(I,J):
            y=((h-i)*L+g)/(sign-g/B)
            solve(i*L+sign*y,y)
    assert len(roots)==19*r*r//8
    print("r",r,"verified stationary peaks",len(roots),
          "smallest negative-Hessian eigenvalue",min(z[2] for z in roots))
    return roots

if __name__=='__main__':
    certify()
    for r in (4,8,16):
        finite(r)
