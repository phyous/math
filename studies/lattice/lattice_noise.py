# /// script
# requires-python = ">=3.12"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Uniform analytic envelope and direct interval checks of the reflected lattice response.
The input lattice has shear 1/4. No use of an unproved spectral hypothesis."""
from fractions import Fraction as Q
from functools import cache
from math import factorial as fact,ceil
from flint import arb,ctx
ctx.dps=555
pi=arb.pi()
def ball(x):
    return arb(x.numerator)/x.denominator
@cache
def divisors(m):
    return [d for d in range(1,m+1) if m%d==0]
@cache
def sigma(m,j):
    return sum(Q(k)**j for k in divisors(m))
def XI(r):
    h=arb(r)/2
    return arb(r).zeta()*h.gamma()/(pi**h)
xi={s:XI(2*s) for s in [3,6]}
phi={s:XI(2*s-1)/xi[s] for s in [3,6]}
p={s:[fact(s-1+j)//(fact(j)*fact(s-1-j)) for j in range(s)] for s in [3,6]}
B={s:4500*sum(p[s])*fact(s)*5**(s+1) for s in [3,6]}
M=Q(0)
for s in [3,6]:
    assert xi[s]>arb(1)/17 and 0<phi[s]<2
    Ymin=arb(3).sqrt()/2
    assert 4*pi*Ymin/10>1 and (-pi*Ymin/10).exp()<arb(4)/5
    assert 2*pi+(s-1)*10/Ymin<66 and 10/Ymin<13
    M+=Q(100,18)*B[9-s]*(s*10**(s-1)*fact(s+1)*Q(10,3)**(s+1)
        +(B[s]+2*(s-1)*13**s)*2*Q(10,3)**2)
assert M<10**27
t,u=Q(43,8),Q(43691,256)
weights={1:1+Q(2,9)/(t*u),2:-1/t-1/u,4:Q(7,9)/(t*u)}
factor=sum(w*sigma(m,-5)/m**3/sigma(m,1) for m,w in weights.items())
assert factor==Q(1863680,1878713) and sum(map(abs,weights.values()))<Q(6,5)
leading=4*pi/(3*xi[3])*ball(factor)
q=(-pi*36).exp()
envelope=arb(24)/5*10**27*q/(1-q)
assert envelope<arb('4e-22')
print('Envelope constant',float(M),'factor',factor,'at y=20',envelope.str(12))

def reduce_mod(x,y):
    # Exact translations and inversion preserve D.
    while True:
        x-=round(x)
        g=x*x+y*y
        if g>=1:
            assert y*y>=Q(3,4)
            return x,y
        x,y=-x/g,y/g

@cache
def coeff(s,x,y,T):
    # Fourier tail after N in either real derivative bounded by
    # B[s] exp(-pi*(N+1)*y), separated from the arithmetic error.
    N=ceil((2*T+55)/y)
    a,b=ball(x),ball(y)
    h,k=arb(0),s*b**(s-1)+(1-s)*phi[s]*b**(-s)
    e=(-2*pi*b).exp()
    for n in range(1,N+1):
        scale=2*e**n*n**(s-1)*ball(sigma(n,1-2*s))/xi[s]
        freq=2*pi*n
        inv=1/(2*b*freq)
        terms=[v*inv**r for r,v in enumerate(p[s])]
        h-=scale*freq*sum(terms)*(2*n*a).sin_pi()
        k-=scale*sum((freq+j/b)*t for j,t in enumerate(terms))*(2*n*a).cos_pi()
    tail=arb(0,(B[s]*(-pi*(N+1)*b).exp()).upper())
    return h+tail,k+tail

def D(x,y,T):
    u,v=reduce_mod(x,y)
    a,b=coeff(6,u,v,T); c,d=coeff(3,u,v,T)
    return ball(v)**2*(a*d-b*c)/18

def avg(n,x,y,f):
    return sum(f(((n//d)*x+b)/d,(n//d)*y/d)
               for d in divisors(n) for b in range(d))/ball(sigma(n,1))
def signal(T,m):
    def odd(x,y):
        return sum(ball(c)*avg(l,x,y,lambda a,b:D(a,b,T)) for l,c in weights.items())
    return 2*avg(m,Q(1,4),Q(T),odd)

for T in [5,10,20,50,100,200]:
    V=signal(T,1)
    ratio=V/(2*leading*T**7*(-2*pi*T).exp())
    print('height',T,'mirror difference',V.str(12),'ratio to leading term',ratio.str(11))
    assert 1<ratio<1+arb(1)/T
    if T==20:
        assert arb('4e-44')<V<arb('5e-44')
        for m in [2,3,4,5,7,8,11,12,16,20,23,29,32]:
            w=abs(signal(T,m))
            assert w<V and w>0
            print('index',m,'absolute difference',w.str(11))
