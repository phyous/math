#!/usr/bin/env python3
"""Companion stress checks. Run with Python >=3.10. No external data.
A. Integral determinant-one matrices in a fixed height box. Compare brute force on
first columns and determinants with trace + factorization, and average over lines.
B. Angular cyclic-distance kernel, singular, clustered, sparse, tiny subprobabilities.
Part B is floating diagnostic. No finite check establishes the asymptotic results.
"""
from math import gcd,isqrt,log,exp,log1p,cosh,sinh,sin,pi,asinh
from random import Random
from itertools import product
from collections import Counter
rng=Random(120630)

def complete_from_col(R):
    # Direct first and second column enumeration, with determinant fixing fourth entry.
    for a,c in product(range(-R,R+1),repeat=2):
        if gcd(a,c)!=1:continue
        if c==0:
            for b in range(-R,R+1):yield a,b,c,a
        else:
            d0=next(i for i in range(abs(c)) if (i*a-1)%c==0)
            for d in range((d0+R)%abs(c)-R,R+1,abs(c)):
                b=(a*d-1)//c
                if abs(b)<=R: yield a,b,c,d

def trace_envelope(R,p):
    """Principal congruence subgroup, representative +I."""
    H=R//p
    for b in range(-H,H+1):
        yield (1,p*b,0,1)
        if b:yield (1,0,p*b,1)
    for n in range(-(2*R+2)//(p*p), (2*R+2)//(p*p)+1):
        for A in range(-H-1,H+2):
            D=p*n-A
            if abs(1+p*A)>R or abs(1+p*D)>R: continue
            m=A*D+n
            if m==0 or abs(m)>H*H:continue
            for f in range(1,isqrt(abs(m))+1):
                if m%f or abs(m//f)>H:continue
                vals={f,m//f,-f,-m//f}
                for B in vals:yield (1+p*A,p*B,p*(m//B),1+p*D)

def lines_count(R,p):
    # Slopes y/x, with vertical indexed by p. Matrices counted with both signs.
    out=[0]*(p+1); scalar=0
    ordinary=0; sum_other=0;principal=set(); total=0
    for a,b,c,d in complete_from_col(R):
        assert (a*d-b*c)==1 and max(map(abs,(a,b,c,d)))<=R
        total+=1
        if c%p==0:ordinary+=1
        mask=[(c+(d-a)*x-b*x*x)%p==0 for x in range(p)]+[b%p==0]
        n=sum(mask)
        for x,t in enumerate(mask):out[x]+=t
        if a%p==1 and d%p==1 and b%p==c%p==0:principal.add((a,b,c,d))
        if (a-d)%p==b%p==c%p==0:
            assert n==p+1;scalar+=1
        else:
            assert n<=2
            sum_other+=n
    assert out[0]==ordinary and sum(out)==sum_other+scalar*(p+1)
    assert total<=40*R*R and sum(out)<=scalar*(p+1)+2*(total-scalar)
    other=list(trace_envelope(R,p))
    assert set(other)==principal and len(other)==len(principal) and scalar==2*len(other)
    return total,ordinary,(p+1)*total,scalar

def angular():
    # Bound individual spherical pair majorants on exact cells and a worst-sign real law.
    ratio=0; geometric=0; tested=0
    for k in [0,1,2,4,5,6,7,8]:
        N=2**k
        for offset in [0,0.999999]:
            a=(k+offset)*log(2.)
            pows=[.5,.500001,.65,.8,.95,.9999,1.]
            for shape in range(8):
                sites=list(range(N))
                if shape==0: w=[1.]*N
                elif shape==1:w=[float(j==0) for j in sites]
                elif shape==2:w=[exp(rng.uniform(-80,0)) for j in sites]
                elif shape==3:w=[1/(1+j) for j in sites]
                elif shape==4:w=[.25**(j.bit_count())*.75**(k-j.bit_count()) for j in sites]
                elif shape==5:w=[float(j<1+isqrt(N)) for j in sites]
                elif shape==6:w=[float(j%3==0) for j in sites]
                else:w=[(1+(j%4))**-2 for j in sites]
                scale=(1 if shape<3 else 10**rng.uniform(-12,0))/sum(w)
                w=[v*scale for v in w]
                S=sum(x*x for x in w)
                ang=[2*pi*(j+rng.choice([0,.999999,rng.random()]))/N for j in sites]
                pairs=Counter()
                for i in sites:
                    for j in sites:
                        gap=min(abs(i-j),N-abs(i-j))
                        D=2*asinh(sinh(a)*abs(sin((ang[i]-ang[j])/2)))
                        geometric=max(geometric,(1+gap)*exp(-D/2))
                        pairs[gap]+=w[i]*w[j]
                assert geometric<=2.000001
                for g in pows:
                    K=sum(weight*(1+gap)**(-g) for gap,weight in pairs.items())
                    ratio=max(ratio,K/((1+a)*S**g))
                    assert K<=4*(1+a)*S**g
                    for T in (1,6,15,80):
                        for r in (0,1,10,100):
                            L=exp(T-r)*S
                            assert exp(T-g*r)*K<=4*(1+a)*exp((1-g)*T)*(L+L**.5)
                            tested+=1
    print('angular weighted estimates',tested,'largest normalized sum',round(ratio,6),'largest normalized chord',round(geometric,6))
def root_count_check():
    trials=0
    for p in (3,5,7,11,13,17,19,23,29):
        for j in range(1,10):
            m=p**j
            if m>30000:break
            # Worst case over all right sides of the completed square.
            counts=Counter(x*x%m for x in range(m))
            assert max(counts.values())<=2*p**(j//2)
            trials+=m
    print('odd prime power square-root classes',trials)
if __name__=='__main__':
    N=cases=ordinary=tests=0
    for p in [5,7,11,13,17,19,23,31,47,59,71,103]:
        for R in sorted(set([1,p//2,p,2*p,3*p,4*p] if p<=13 else [p//2,p])):
            n,X,Y,Z=lines_count(R,p)
            N+=n;ordinary+=X;tests+=Y;cases+=1
            # Crude finite-height constant. The proof only needs a p-independent bound.
            assert X<=40*(R+1)
    print('height boxes',cases,'determinant-one matrices counted with repeats',N,'standard subgroup',ordinary,'line incidences tested',tests)
    root_count_check();angular()
