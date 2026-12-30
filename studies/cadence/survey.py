"""Uniform-frequency bounds, period-restricted examples and exact one-hit integration."""
import csv
from fractions import Fraction as F
from math import gcd,floor,ceil
from collections import defaultdict
from functools import cache
from itertools import combinations
@cache
def gaps(places,a):
    u=sorted(set(x*a%1 for x in places))
    return tuple(y-x for x,y in zip(u,u[1:]+[u[0]+1]))
def terms(places,w,restrict=True):
    """A list of per-denominator contributions before dividing by length.
    With restrict, take only frequencies from w to 1, conditioning included."""
    places=tuple(places)
    v=defaultdict(F)
    for q in range(1,ceil(1/w)):
        for a in range(int(restrict),q+1):
            if gcd(a,q)>1: continue
            assert not restrict or F(a,q)>w
            unit=F(1,(2 if a in (0,q) else 1)*q)
            if restrict:unit/=1-w
            v[q]+=unit*sum(max(g-q*w,0)**2 for g in gaps(places,a))
    return v
def bounds(places,w,N,k=1,restrict=True):
    assert (N//k)*w>=max(4,k+2)
    v=terms(places,w,restrict)
    return sum(v.values())/N,sum(a/(N-2*k*q) for q,a in v.items())
def exact(places,w,N,restrict=True):
    # Each cluster at a/q has a first and last observing time.
    # Positive detuning exposes a gap controlled by the last time of its
    # left cluster and the first of the next. Negative exchanges the roles.
    assert N*w>=4
    places=tuple(places);S=F()
    for q in range(1,ceil(1/w)):
        for a in range(int(restrict),q+1):
            if gcd(a,q)>1:continue
            cluster=defaultdict(list)
            for h in places:
                for j in range(q):
                    v=F(a,q)*(h+j)%1
                    cluster[v].extend([h+j,h+j+q*((N-1-j)//q)])
            xs=sorted(cluster)
            for u,v in zip(xs,xs[1:]+[xs[0]]):
                gap=(v-u)%1 or 1
                assert gap>(1-q*w)/(N-2*q),('possible endpoint crossing',q,a,gap)
                if gap<=w: continue
                if a<q:
                    S+=(gap-w)**2/(2*(max(cluster[u])-min(cluster[v])))
                if a>0:
                    S+=(gap-w)**2/(2*(max(cluster[v])-min(cluster[u])))
    return S/(1-w) if restrict else S
if __name__=='__main__':
    cases={'even':(0,F(1,3),F(2,3)),'shift':(0,F(1,6),F(1,2)),
           'stagger':(0,F(1,10),F(1,2)),'close':(0,F(1,24),F(1,2))}
    out=[]
    for X,N in [(20,365),(25,730),(50,1095),(50,1825),(50,3650)]:
        w=F(1,X)
        for k in [1,3]:
            bench=None
            for tag,places in cases.items():
                lo,hi=bounds(places,w,N,k)
                value=exact(places,w,N) if k==1 else None
                if k==1:
                    assert lo<=value<=hi
                    lo=hi=value
                if bench is None:bench=lo,hi
                change_min,change_max=1-hi/bench[0],1-lo/bench[1]
                out.append([X,N,k,tag,str(lo),str(hi),float(lo),float(hi),float(change_min),float(change_max)])
                print(X,N,k,tag,*['%.7f'%(float(z)*100) for z in (lo,hi,change_min,change_max)],flush=True)
    with open('surveys.csv','w') as f:
        w=csv.writer(f);w.writerow(['reciprocal_width','days','min_events','layout','lo_fraction','hi_fraction','lo','hi','relative_cut_lo','relative_cut_hi']);w.writerows(out)
