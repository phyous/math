# /// script
# requires-python = ">=3.10"
# dependencies = ["mpmath>=1.3", "numpy>=2"]
# ///
"""Two fixed visits per repeating block. Distinct checks of the new contrast."""
from math import gcd,fsum,sqrt,log,pi
from fractions import Fraction as F
from collections import defaultdict
import mpmath as mp
import numpy as np
import csv
from survey import gaps

mp.mp.dps=45
def chi(t):return [0,1,-1,-1,1][t%5]
def mu_vec(X):
    mu=np.ones(X+1,dtype='int8')
    prime=np.ones(X+1,dtype='bool')
    for t in range(2,X+1):
        if not prime[t]:continue
        mu[t::t]*=-1;mu[t*t::t*t]=0;prime[2*t::t]=False
    mu[0]=0
    return mu
def arithmetic(X):
    q=np.arange(0,X+1,dtype=np.int64)
    a=mu_vec(X)*np.array([0,1,-1,-1,1])[q%5]*q
    b=np.zeros_like(q)
    for t in np.flatnonzero(a):b[t::t]+=a[t]
    # Direct integration weights of the resonances. Independently sum
    # constant, linear and three quadratic densities at every numerator.
    for q in range(1,min(X,400)+1):
        ind=[k for k in range(1,5*q) if gcd(k,q)==1]
        assert sum(chi(k) for k in ind)==0
        assert sum(chi(k)*k for k in ind)==0
        for a0 in (0,1,5):
            assert sum(chi(k)*(a0*q-k)**2 for k in ind)==4*q*b[q]
    return b
def D(X,coeff):
    t=np.arange(1,X+1)
    y=t/X
    k=sum(sign*np.maximum(v/5-y,0)**2 for sign,v in [(1,4),(1,1),(-1,3),(-1,2)])
    return 12/125*np.sum(k*coeff[1:X+1]/(t*t))
def rational(X,coeff):
    def h(q):
        # Integer kernel after multiplying by (5X)^2
        return sum(sign*max(y*X-5*q,0)**2 for y,sign in [(4,1),(1,1),(2,-1),(3,-1)])
    return sum(F(12*int(coeff[q])*h(q),125*q*q*(5*X)**2) for q in range(1,X))
def direct(X):
    total=F(0)
    for q in range(1,X):
        for a in range(1,5*q+1):
            if gcd(a,q)>1:continue
            for b in [1,2]:
                for g in gaps((F(0),F(b,5)),a):
                    total+=(3-2*b)*3*F((5*q-a)**2,125*q**3)*max(g-F(q,X),0)**2
    return total
def integrate(X,N,b):
    # Direct finite schedule observed over N blocks. Ordered interval
    # boundaries can change only across the following rational knots.
    t=[5*n+h for n in range(N) for h in (0,b)]
    diffs={u-v for u in t for v in t if u>v}
    knots=sorted({F(0),F(1)}|{F(j*X+i,d*X) for d in diffs for j in range(d+1)
                    for i in (-1,0,1) if 0<j*X+i<d*X})
    def residual(f):
        a,d=f.numerator,f.denominator
        vals=sorted(k*a%d for k in t)
        return sum(max(0,X*(z-y)-d) for y,z in zip(vals,vals[1:]+[d]))/(d*X)
    u=residual(knots[0]);out=[];flat=[]
    for l,r in zip(knots,knots[1:]):
        v=residual(r);d=float(r-l);x=float(1-l)
        # Exact integral of 3(1-f)^2 times a linear function at floating precision.
        out.append(d*(1.5*x*x*(u+v)-x*d*(u+2*v)+d*d*(u+3*v)/4))
        flat.append(d*(u+v)/2)
        u=v
    return fsum(out),fsum(flat),len(knots)
def char(m):
    if m==5:return list(map(chi,range(5)))
    if m==8:return [0,1,0,-1,0,-1,0,1]
    if m==12:return [0,1,0,0,0,-1,0,-1,0,0,0,1]
    g={7:3,9:2}[m]
    a=[0]*m
    for i in range(6):a[g**i%m]=mp.expjpi(2*mp.mpf(i%3)/3)
    return a
def project():
    n=50
    divs={q:[d for d in range(1,q+1) if q%d==0] for q in range(1,n+1)}
    s=mp.mpc('-.27','5.03')
    count=0;err=0
    for m in [5,7,8,9,12]:
        x=char(m)
        c=lambda i:x[i%m]
        B=sum(c(i)*i*i for i in range(m))
        assert abs(B)>1
        for l in [2,3,5,7,11]:
            if m%l==0:continue
            T=m*l
            h=[(mp.mpf(i)/T)**(s+2)+(1-mp.mpf(i)/T)**(s+2) for i in range(1,T)]
            h=[1]+h
            K=sum(mp.conj(c(i))*h[i] for i in range(T))
            K1=sum(mp.conj(c(i))*h[i*l] for i in range(m))
            # No Gauss-sum substitutions here. Direct sum over all actual offsets.
            gap=[sum(mp.conj(c(i))*h[i*k%T] for i in range(T)) for k in range(T)]
            a={};h1={}
            for q in range(1,n+1):
                r=[0]*T
                for k in range(1,T*q):
                    if gcd(k,q)==1:r[k%T]+=(T*q-k)**2
                a[q]=sum(u*v for u,v in zip(r,gap))/(q*q*B)
                h1[q]=sum(a[q//d]*c(d) for d in divs[q])
                check=h1[q]-(c(l)*h1[q//l] if q%l==0 else 0)
                expected=(l*K*(1-c(l)*l)+(l**3*K1 if q%l else 0))/q
                err=max(err,abs(expected-check));count+=1
    assert err<mp.mpf('1e-34')
    print(count,'projected coefficient checks, maximum error',mp.nstr(err,7))
if __name__=='__main__':
    project()
    X=250000
    coeff=arithmetic(X)
    L1=2*log((1+sqrt(5))/2)/sqrt(5)
    limit=48/3125*pi**2/6/L1
    print('400 denominator moment identities. Limiting difference',limit)
    with open('blocks.csv','w') as f:
        wr=csv.writer(f);wr.writerow(['width_inverse','D','direct_ratio','limit','difference'])
        for n in [3,4,5,6,8,10,12,16,20,25,32,64,100,128,256,512,1024,4096,8192,20000,100000,250000]:
            v=D(n,coeff);r=''
            if n<=64:
                r=direct(n)
                assert r==rational(n,coeff)
                assert abs(float(r)-v)<1e-15
            wr.writerow([n,v,str(r),limit,v-limit])
    with open('actual.csv','w') as f:
        wr=csv.writer(f);wr.writerow(['width_inverse','Nblocks','knots','Nmiss_day1','Nmiss_day2','difference','infinite_blocks','uniform_difference'])
        for y in [4,8,16]:
            for N in [4,8,16,32,64,128]:
                v,a,i=integrate(y,N,1);z,b,j=integrate(y,N,2)
                P=N*(v-z);ref=D(y,coeff)
                wr.writerow([y,N,i+j,N*v,N*z,P,ref,N*(a-b)])
                print(y,N,i+j,P,ref,N*(a-b),flush=True)
            assert abs(P-ref)<0.005 and abs(N*(a-b))<0.005

