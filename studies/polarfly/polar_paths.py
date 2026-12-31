"""Audit conditional disjointness of the direct and restored paths for all
endpoint choices and first/last live sets for q=2,3,5. Test fixed-quota
conditional bound against exact inclusion-exclusion across sizes at q=3."""
from itertools import combinations, product
from math import comb
from fractions import Fraction as F
from polar_quota import misses,powers,scale,up

def trial(q):
    pts=[(1,0,0)]+[(r,1,0) for r in range(q)]+[(r,s,1) for r,s in product(range(q),repeat=2)]
    ns={i:set() for i in range(len(pts))}
    edge={}
    for i,j in combinations(ns,2):
        if sum(x*y for x,y in zip(pts[i],pts[j]))%q==0:
            edge[i,j]=edge[j,i]=1<<(len(edge)//2)
            ns[i].add(j);ns[j].add(i)
    def paths(u,y,seen):
        if u==y:yield 0
        elif len(seen)<=4:
            for w in ns[u]-seen:
                for mask in paths(w,y,seen|{w}):yield mask|edge[u,w]
    M=len(edge)//2
    def subsets(D):
        return [set(u) for i in range(len(D)+1) for u in combinations(D,i)]
    seen=cases=0
    for x,y in combinations(ns,2):
        common=ns[x]&ns[y];e=int(y in ns[x]);c=len(common)
        A=ns[x]-common-{y}; B=ns[y]-common-{x}
        a=len(A);b=len(B);n=a+b+e+2*c
        for u in A:assert len(ns[u]&B)<=1
        for v in B:assert len(ns[v]&A)<=1
        D={(u,v) for u in A for v in ns[u]&B}
        assert (e and not D) or (not e and len(D)>=max(a,b)-1)
        for S,T in product(subsets(A),subsets(B)):
            i=len(S);j=len(T)
            used=0;h=d=0
            for u,v in product(S,T):
                if v in ns[u]:
                    mask=edge[u,v];d+=1
                else:
                    z,=ns[u]&ns[v]
                    assert z!=x and z!=y
                    if z in S or z in T:continue
                    mask=edge[u,z]|edge[z,v];h+=1
                assert not (mask&used)
                used|=mask
            assert h>=max(0,i*j-d*(1+(i>1)+(j>1)))
            seen+=1
        if q!=3:continue
        # Exact number of K-subsets missing all paths, by union of edge masks.
        z={0:1}
        for path in paths(x,y,{x}):
            for w,d in list(z.items()):z[w|path]=z.get(w|path,0)-d
        for k in range(M+1):
            actual=sum(t*comb(M-m.bit_count(),k-m.bit_count()) for m,t in z.items() if k>=m.bit_count())
            bound=0
            for i,j,w in product(range(a+1),range(b+1),range(c+1)):
                V=k-i-j-w;U=M-n
                if not 0<=V<=U:continue
                p=up(scale*(U-V),U);r=scale-scale*V*(V-1)//(U*(U-1))
                bound+=comb(a,i)*comb(b,j)*(1+w)*comb(U,V)*misses(e,a,b,i,j,powers(p),powers(r))
            assert 0<=actual*scale<=bound
            cases+=1
    print(q,seen,'disjointness cases',cases,'inclusion-exclusion cases')
for q in (2,3,5):trial(q)
