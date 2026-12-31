"""Strengthen the 993-router reliability lower bound by degree conditioning
and retaining direct links. Exact integer ratios, stdlib. See paper.md."""
from math import comb
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
types={(1,0,30,31):992,(1,1,30,30):14880,(0,1,30,30):496,(0,1,30,31):29760,(0,1,31,31):446400}
def pm(n,k,r):return comb(n,k)*r**k*(1-r)**(n-k)
def poly(w):
    p=[F(1)]
    for t in w:
        p=[x+y*t for x,y in zip(p+[0],[0]+p)]
    return p

@lru_cache(None)
def adjust(b,i,r):
    # Out of b possible last links, for fixed live first set of size i.
    # At most i holes in each of two matchings and >= i-1 direct interiors.
    s=1-r*r
    h=([2]*i+[0]*b)[:b] if i!=1 else [1]*min(2,b)+[0]*max(b-2,0)
    d=[0]*(b-max(i-1,0))+[1]*max(i-1,0)
    assert len(h)==len(d)==b
    z=[s**(-x)/(1+r)**y for x,y in zip(h,d)]
    return [x/comb(b,j) for j,x in enumerate(poly(z))]

def tails(e,c,a,b,r,retain=True):
    s=1-r*r
    P=[pm(a,i,r) for i in range(a+1)]
    Q=[pm(b,j,r) for j in range(b+1)]
    q=[F(0)]*(b+3)
    for i,j in product(range(a+1),range(b+1)):
        corr=F(1)
        if not e and retain:corr=min(adjust(b,i,r)[j],adjust(a,j,r)[i])
        if not e and not retain:corr=s**(-min(2*i,2*j,i*j))
        u=P[i]*Q[j]*(1-r)**e*s**(i*j)*corr
        assert u<=P[i]*Q[j]
        if c==0:q[min(i,j)]+=u
        else:
            q[min(i,j)]+=u*(1-r)**2
            q[min(i+1,j)]+=u*r*(1-r)
            q[min(i,j+1)]+=u*r*(1-r)
    for d in range(len(q)-2,-1,-1):q[d]+=q[d+1]
    return q

def cert(r,retain=True):
    p=[F(0)]*12
    for key,w in types.items():
        a=tails(*key,r,retain)
        for j in range(len(p)):p[j]+=a[j]*w
    a=F(0)
    out=[]
    for j,c in enumerate(p):
        out.append(1-c-a)
        a+=32*pm(31,j,r)+961*pm(32,j,r)
    return out

if __name__=='__main__':
    assert sum(types.values())==comb(993,2)
    for R in (42,43,44,45,46,47,48,50):
        r=F(R,100)
        vals=cert(r)
        best=max(vals)
        print('retention',R,'best min degree',vals.index(best),'success lower (truncated to 9 places)',best*10**9//1/10**9,'no degree cutoff',float(vals[0]),flush=True)
        if R in (45,48):
            print('first six cutoffs',list(map(float,vals[:6])))
            ref=cert(r,False)
            print('using only the worst counts of missing interiors',max(map(float,ref)))
            assert best>F({45:933013,48:995117}[R],10**6)
