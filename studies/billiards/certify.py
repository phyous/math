# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Independent placement certificates by direct orbit sums and curvature envelopes."""
from flint import arb,ctx
from fractions import Fraction as F
from math import gcd
from functools import cache
import csv
ctx.prec=160
L=2**55
@cache
def orbit(n):
    v=[arb(0) for _ in range(3)]
    for b in range(1,n):
        if gcd(b,n)==1:
            y=(arb(b)/n).sin_pi()
            v[0]+=y
            v[1]+=y*y
            v[2]+=y*y*y
    w=[]
    for z in [arb.pi()/2*v[0],2*v[1],4*v[2]]:
        t=z*L/n
        a=int(t.lower().floor().unique_fmpz())
        assert a>=0 and a-1<t<a+2
        w.append((max(0,a-1),a+2))
    return w
def weights(X,j):
    return [(n,*orbit(n)[j-1]) for n in range(2,X)]
def sample(W,X,S,i):
    # Return integer enclosure of L * (P at offset i/S) * (SX)^2.
    assert S%2==0
    D=X*S
    v=z=0
    for n,a,b in W:
        x=(n*(D//2-i))%D
        u=x-n*S;t=D-x-n*S
        g=(u*u if u>0 else 0)+(t*t if t>0 else 0)
        v+=g*a;z+=g*b
    return v,z
def slope(W,X,S,i):
    # Derivative divided by 2, scaled by LX^2 S, on [0,1/2].
    lo=hi=0
    for n,a,b in W:
        if n%2:
            d=n*(max(0,X*S//2-(S-i)*n)-max(0,X*S//2-(S+i)*n))
        else:d=-n*max(0,X*S-(S+i)*n)
        lo+=d*(a if d>=0 else b)
        hi+=d*(b if d>=0 else a)
    return lo,hi
def audit(X,j):
    W=weights(X,j)
    # Strictly convex on [0,1/2], since the even n=2 square is active.
    S=2**35
    a,b=0,S//2
    assert slope(W,X,S,a)[1]<0<slope(W,X,S,b)[0]
    while b>a+1:
        i=(a+b)//2
        lo,hi=slope(W,X,S,i)
        if lo>0:b=i
        elif hi<0:a=i
        else:
            a,b=i-1,i+1
            break
    assert slope(W,X,S,a)[1]<0<slope(W,X,S,b)[0]
    left,right=sample(W,X,S,a)
    # tangent at left to bracket the minimum from below
    left+=2*slope(W,X,S,a)[0]*(b-a)
    base=sample(W,X,S,0)
    ratio_lo=F(left,base[1]);ratio_hi=F(right,base[0])
    assert ratio_hi-ratio_lo<F(1,10**11)
    # P is semiconcave, even at wraps which have only downward derivative
    # jumps. On a mesh of spacing 1/H, downward correction M/(8H^2)
    # equals sum(n^2 W_n)/(2 H^2 X^2), W_n = A(n)/n.
    correction=sum(n*n*m for n,l,m in W)
    H=8
    while True:
        bound=2*min(sample(W,X,H,i)[0] for i in range(H//2,(X-2)*H//2+1))-correction
        if bound*S*S>2*right*H*H:break
        H*=2
        if H>64:raise ArithmeticError((X,j,'outside the certified range'))
    outer=F(bound,2*H*H*X*X*L)
    return [X,j,a,b,S,float(F(a+b,2*S)),float(ratio_lo),float(ratio_hi),str(ratio_lo),str(ratio_hi),H,str(outer),str(F(right,L*(S*X)**2))]
if __name__=='__main__':
    exact={int(r['X']):r for r in csv.DictReader(open('global.csv'))}
    with open('certificates.csv','w') as f:
        wr=csv.writer(f)
        wr.writerow(['X','power','left','right','scale','offset','ratio_lo','ratio_hi','lower_fraction','upper_fraction','mesh','outside_floor','inside_ceil'])
        for X in [64,100,256,512,1024]:
            for j in [1,2,3]:
                r=audit(X,j)
                assert F(r[-2])>F(r[-1])
                if j==2:
                    row=exact[X]
                    d=F(row['offset_exact'])
                    assert F(r[2],r[4])<d<F(r[3],r[4])
                    assert F(r[8])<=F(row['minimum'])/F(row['opposite'])<=F(r[9])
                wr.writerow(r)
                print(X,j,r[5],r[6],r[10],float(F(r[-2])-F(r[-1])),flush=True)
