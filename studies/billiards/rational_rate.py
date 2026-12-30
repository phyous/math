"""Independent sign certificate using rational arithmetic and the Python standard library.
No Arb, trigonometric evaluations, numerical quadrature, or calls to signs.py.
This computes wider enclosures than signs.py. It reuses the proved window geometry.
"""
from fractions import Fraction as Q
from math import comb,factorial,isqrt
from collections import Counter
import csv
assert __debug__
def atan(x):
    s=sum(Q((-1)**k,(2*k+1)*x**(2*k+1)) for k in range(46))
    return s,s+Q(1,93*x**93)
a,b=atan(5)
c,d=atan(239)
pi0=16*a-4*d
pi1=16*b-4*c
assert 3<pi0<pi1<Q(22,7)
assert pi1-pi0<Q(1,10**61)
S=10**22
# The positive kth cotangent correction is |B_2k|*pi^(2k)/(2k)! / n^(2k-1).
B=[Q(1)]
coeff=[0]
for j in range(1,43):
    B.append(-sum(comb(j+1,r)*B[r] for r in range(j))/(j+1))
    if not j%2:
        lo=int(abs(B[j])*pi0**j*S/factorial(j))
        hi=int(abs(B[j])*pi1**j*S/factorial(j))
        assert lo==hi
        coeff.append(lo)
assert B[2]==Q(1,6) and B[4]==Q(-1,30)
def weights(M):
    w=[0,0]
    for a,b,k in [(2,10,21),(10,100,10),(100,1000,5),(1000,M+1,3)]:
        # zeta(2k)<2 and a geometric series bound after the last term.
        assert 4*S*a*Q(1,4*a*a)**(k+1)/(1-Q(1,4*a*a))<1
        for n in range(a,min(M+1,b)):
            s=0
            # For n>0, floor(floor(z)/n) = floor(z/n) for real z.
            y=n
            for i in range(1,k+1):
                s+=coeff[i]//y
                y*=n*n
            w.append(n*S-s)
    assert len(w)==M+1
    # Remove multiples of each prime in reverse order. This is a product
    # of differences over primes, independent of the divisor recursion.
    crossing=bytearray(M+1)
    for p in range(2,M+1):
        if crossing[p]:continue
        for j in range((M//p)*p,p-1,-p):
            w[j]-=w[j//p]
            crossing[j]=1
    # Raw error per C <=22 units. At most n signed errors contribute to
    # A(n). Dividing by n plus final flooring costs less than 24 units.
    return [0]+[w[i]//i for i in range(1,M+1)]
def compute(N,w):
    T=N*N;v0=v2=0;h=4*N
    for n in range(2,4*N//5+1):
        if n&1:
            G=(h-5*n)**2+max(h-11*n,0)**2
        else:
            G=max(2*h-11*n,0)**2
        u=w[n]*G
        v0+=u*(T+n);v2+=u*n*n
    z=Q(v0,S*T*(8*N)**2)
    # 1/(1-x) = 1+x+x^2/(1-x), with mean x=n/T and 0<x<=2n/T.
    r=Q(2*v2,S*T*(T-2*N)*(8*N)**2)
    # Error in the full positive weight (T+n)/T+2 n^2/(T(T-2N))
    # is below 24*2*N/S before normalization. Harmonic sum <= bit_length + 1.
    pad=Q(48*N,S)
    density=Q(100*T*(1+N.bit_length()),12*N*(T-2*N)**2)
    base=Q(24,55)+Q(692,9075*N)
    assert z-pad>0 and N>10
    return pi0*pi0*(z-pad)/(2*N)-density-base,pi1*pi1*(z+r+pad)/(2*N)+density-base
def integral(n,u,v):
    # Enclose multiplication by n^(3/2) using integer square roots.
    k=isqrt(n*10**48)
    L=Q(n*k,10**24);H=Q(n*(k+1),10**24)
    return min(u*L,u*H),max(v*L,v*H)
def directed(x,lower):
    y=(x if lower else -x)*10**9
    a=y.numerator//y.denominator
    return f'{(a if lower else -a)/10**9:.9f}'
def main():
    tests=list(csv.DictReader(open('test_plan.csv')))
    assert len(tests)==44
    def inputs(row):
        n=int(row['N'])
        if row['series']=='raw':return [(1,n)]
        # Equivalent to the three consecutive differences used in the plan.
        return [((-1)**(3-j)*comb(3,j)*4**j,n*2**j) for j in range(4)]
    ns=sorted(set(n for r in tests for _,n in inputs(r)))
    W=weights(max(ns)*4//5)
    print('Built',len(W)-1,'independent integer weights',flush=True)
    vals={n:compute(n,W) for n in ns}
    result=Counter()
    with open('rational_signs.csv','w') as dst:
        w=csv.writer(dst);w.writerow(['series','index','N','sign','low','high','result'])
        for r in tests:
            lo=hi=Q(0)
            for k,n in inputs(r):
                low,high=vals[n]
                lo+=min(k*low,k*high)
                hi+=max(k*low,k*high)
            s=int(r['sign'])
            v=1 if lo>0 else -1 if hi<0 else 0
            tag='inconclusive' if v==0 else 'match' if v==s else 'miss'
            result[r['series'],tag]+=1
            lower,upper=integral(int(r['N']),lo,hi)
            w.writerow([r['series'],r['k'],r['N'],s,directed(lower,True),directed(upper,False),tag])
    print(result)
    # No use of the primary result until the independent file is closed.
    with open('signs.csv') as h,open('rational_signs.csv') as g:
        for r,u in zip(csv.DictReader(h),csv.DictReader(g),strict=True):
            assert all(r[k]==u[k] for k in ['series','index','N','sign','result'])
            assert Q(u['low'])<=Q(r['high']) and Q(u['high'])>=Q(r['low'])
    print('All 44 finite signs agree. Every pair of enclosures overlaps.')
if __name__=='__main__':main()
