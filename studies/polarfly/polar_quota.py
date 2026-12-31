"""Two sampling laws; exact integer weights and upwards-rounded conditional bounds.
Standard library. Run beside polar_cut.py. Includes no percolation simulation."""
from math import comb
from functools import lru_cache
from itertools import product
from fractions import Fraction as F
from polar_cut import types
M=15872
scale=10**34
def up(n,d):return (n+d-1)//d
def mul(x,y):return up(x*y,scale)
@lru_cache(None)
def powers(x):
    p=[scale]
    for _ in range(31*31):
        p.append(mul(p[-1],x))
    return p
@lru_cache(None)
def corr(b,i,j):
    low,high=max(i-1,0),min(i,b)
    return [[(t,comb(d,t)*comb(b-d,j-t)) for t in range(max(0,j+d-b),min(d,j)+1)] for d in sorted({low,high})]
def misses(e,a,b,i,j,P1,P2):
    if e:return P2[i*j]
    # direct links within the two live sets, and restored detours
    m=1+int(i>1)+int(j>1)
    vals=[mul(P1[t],P2[max(i*j-m*t,0)]) for t in range(min(i,j)+1)]
    def cond(b,i,j):
        return up(max(sum(q*vals[t] for t,q in terms) for terms in corr(b,i,j)),comb(b,j))
    return min(cond(b,i,j),cond(a,j,i))
def run(r=None,k=None):
    assert (r is None) != (k is None)
    if k is not None:den=comb(M,k)
    else:den=r.denominator**64
    @lru_cache(None)
    def counts(n,t):
        if k is not None:return comb(M-n,k-t)
        return r.numerator**t*(r.denominator-r.numerator)**(n-t)*r.denominator**(64-n)
    @lru_cache(None)
    def chance(n,t):
        if k is not None:
            u=M-n;v=k-t
            p=up(scale*(u-v),u)
            q=scale-(scale*v*(v-1)//(u*(u-1)))
        else:
            p=scale-r.numerator*scale//r.denominator
            q=scale-r.numerator**2*scale//r.denominator**2
        return powers(p),powers(q)
    bounds=[0]*10
    for (e,c,a,b),mult in types.items():
        n=e+2*c+a+b
        layer=[0]*34
        for i,j in product(range(a+1),range(b+1)):
            w=comb(a,i)*comb(b,j)*mult
            for live in range(1+c): # both common links together already connect the endpoints
                t=i+j+live
                u=w*counts(n,t)*misses(e,a,b,i,j,*chance(n,t))
                layer[min(i+live,j)]+=u
                if live:layer[min(i,j+1)]+=u
        for d in range(len(bounds)):bounds[d]+=sum(layer[d:])
    low=0
    for d in range(len(bounds)):
        bounds[d]+=scale*low
        low+=sum(m*comb(n,d)*counts(n,d) for m,n in [(32,31),(961,32)])
    ans=[10**10-up(x*10**10,den*scale) for x in bounds]
    j=ans.index(max(ans))
    print('links' if k else 'retention',k or r,'degree',j,'outward lower decimal',f'{max(ans)/1e10:.10f}','no cutoff',ans[0]/1e10,flush=True)
    return max(ans)
if __name__=='__main__':
    for fail in (55,52,50):
        r=F(100-fail,100)
        a=run(r=r)
        b=run(k=int(M*r))
        assert a=={55:9730798542,52:9984514992,50:9997446665}[fail]
        if fail==55:
            assert b==9745765649
            assert run(k=int(M*r)+1)==9747283356
