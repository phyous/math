"""Exact coefficient bounds for triples, plus a second small-grid enumeration."""
import csv
from math import gcd
from fractions import Fraction as F
from itertools import combinations
def W(H):
    if H==1:return F(4)
    return sum(F(1,(a*(H-a))**2)+F(2,(a*H)**2) for a in range(1,H) if gcd(a,H)==1)
def T(n):
    # Total Fourier weight is 8, so there is no truncated tail here.
    return 2-sum(W(h)*(F(1,4)-F(h*h,n*n)) for h in range(1,n//2+1))
for n in [18,32,28]:
    print('T',n,T(n),float(T(n)))
assert T(18)<F(1,3)
assert T(32)+F(4,27)<F(1,3)
assert T(18)*4<F(4,3)
assert T(28)*4+F(1,2)<F(4,3)
def check(m):
    a=[i for i in range(m) for q in range(m) if gcd(i,q,m)==1]
    pairs=[]
    for u,v in combinations(range(1,m),2):
        if gcd(u,v,m)>1:continue
        total=0
        for i in a:
            # independently, use product of gaps and the exact pair moments
            l,r=sorted([i*u%m,i*v%m])
            total+=l*(r-l)*(m-r)
        pairs.append(F(1,4)+F(3*total,m**3*len(a)))
    return min(pairs),max(pairs)
ext=list(csv.DictReader(open('extrema.csv')))
assert len(ext)==541 and sum(int(x['triples']) for x in ext)==3710850
for r in ext:
    m=int(r['m'])
    lo=F(int(r['lo_num']),int(r['lo_den']))
    hi=F(int(r['hi_num']),int(r['hi_den']))
    assert F(7,24)<=lo<=hi<=F(1,3)
    assert (hi==F(1,3))==(m==3)
    assert (lo==F(7,24))==(m%2==0 and m&(m-1)!=0)
    if m<=32:assert (lo,hi)==check(m)
print('small cross-checks through 32 and file through 543 agree')
