"""Stress the distinction between per-prefix and per-increment guarantees in rainflow.
Run with Python >= 3.10.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import pairwise, product
from runpy import run_path
old=run_path(str(Path(__file__).resolve().with_name('check.py')))
def optimize(M,lo=100,hi=101):
    # A constant slope over [a+1,b] is feasible iff lo*(2b-1)<=hi*(2a+1).
    dyn=[(1,None)]
    for b in range(1,M+1):
        # start index a >= ceil((lo*(2b-1)-hi)/(2hi)).
        a0=max(0,-((hi-lo*(2*b-1))//(2*hi)))
        dyn.append(min((dyn[a][0]*(1+b-a),a) for a in range(a0,b)))
    end=M
    knots=[end]
    while end:
        a=dyn[end][1]
        assert lo*(2*end-1)<=hi*(2*a+1)
        knots.append(a)
        end=a
    return dyn[M][0],knots[::-1]
def dots(knots):
    return [(F(a+b,2*d-1),d,a,b) for a,b in pairwise(knots) for d in range(a+1,b+1)]
def bits(n):return (n-1).bit_length()
for M in [255,1023,4095]:
    original,ks=old["best"](M,100)
    low,high=min(dots(ks)),max(dots(ks))
    if M == 4095:
        assert ks[-2:] == [3354, 4095]
        expected = [(4095,8189,-904),(3355,6709,1103)]
        for (ratio,d,a,b),(step,exact,excess_bp) in zip((low,high),expected):
            assert d == step and ratio == F(7449,exact), "final chord increment witness"
            assert round(10000*(ratio-1)) == excess_bp, "error rounded to a basis point"
    print('levels',M+1,'bits',bits(original))
    for q,d,a,b in [low,high]:
        print('slope ratio',q,float(q),'witness', [0,d-1,d],'knot interval',a,b)
        assert q==F(((a+b)*d-a*b)-((a+b)*(d-1)-a*b),d*d-(d-1)**2)
    for lo in (100,99):
        n,K=optimize(M,lo,101)
        reported = {255:(217,181), 1023:(565,416), 4095:(1172,787)}
        assert bits(n) == reported[M][100-lo], "fixed per-increment state table"
        print('increment tolerance',lo/100,'to 1.01, minimum bits',bits(n),'runs',len(K)-1,'states',n)
# Check sufficiency via direct four-point evaluation with real variation.
M=6; D=old['damage']
exact=[i**2 for i in range(M+1)]
examples=0
for costs in ([0,1,5,9,14,22,32],[0,2,4,9,14,19,29],[0,1,2,3,4,5,6]):
    ratios=[F(b-a,2*i+1) for i,(a,b) in enumerate(pairwise(costs))]
    a,b=min(ratios),max(ratios)
    observed=set()
    for suffix in product(range(M+1),repeat=5):
        trace=(0,)+suffix
        u=D(trace,exact)-D(trace[:-1],exact)
        v=D(trace,costs)-D(trace[:-1],costs)
        if u:
            z=F(v,u);assert a<=z<=b
            observed.add(z)
        else:assert v==0
        examples+=1
    assert min(observed)==a and max(observed)==b
print(examples,'direct increments bounded, both extrema attained')
