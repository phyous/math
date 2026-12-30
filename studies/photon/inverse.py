# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Reconstruction for two thermal populations. Error bounds at finite points via Arb."""
from flint import arb,acb,acb_series,ctx
from functools import cache
from math import factorial
import csv
ctx.prec=235
def sieve(N):
    mu=[1]*(N+1);mu[0]=0
    primes=bytearray([1])*(N+1)
    for p in range(2,N+1):
        if primes[p]:
            for j in range(p,N+1,p):mu[j]*=-1
            for j in range(2*p,N+1,p):primes[j]=0
            for j in range(p*p,N+1,p*p):mu[j]=0
    test=bytearray(N+1)
    check=[0]*(N+1)
    for i in range(1,N+1):
        if mu[i]:
            for j in range(i,N+1,i):check[j]+=mu[i]
    assert check[1]==1 and not any(check[2:])
    return mu
zeta=arb(5).zeta()
target=120-325/arb(1).exp()
@cache
def fixed(j):
    # x has probability density 5 x^4 on 0..1. Analytic integration with
    # exponential correction from the omitted positive tail x>1.
    X=185
    r=arb(0)
    for b in range(1,X//j+1):
        x=j*b
        r+=arb(-x).exp()/b**5*sum(arb(x**k)/factorial(k) for k in range(5))
    # For x>185, (1+x+x^2/2+...+x^4/24) <= x^4.
    # Terms beyond the cut are bounded by sum_{x>185} x^4 exp(-x).
    assert (arb(187)/186)**4/arb(1).exp()<arb('.4')
    tail=2*arb(186)**4*arb(-186).exp()
    return 120*(zeta-r+arb(0,tail))/j**5
def verify_constant():
    # Direct independent quadrature on selected terms. The singularity at
    # zero is removable. Excise a tiny interval and bound by 5*x^3/j.
    for k in [1,2,4,12,48,350]:
        a=arb('1e-12')
        y=acb.integral(lambda x,bit:5*x**4/((k*x).exp()-1),a,1,
                       abs_tol=arb('1e-48'),rel_tol=arb('1e-50'))
        err=5*a**4/(4*k)
        assert y.real.rad()<arb('1e-42') and (fixed(k)-y.real+arb(0,err)).contains(0)
    check=acb.integral(lambda x,bit:5*x**4*(-x).exp(),0,1)
    assert (check.real-target).contains(0)
    r=acb.zeta_zero(1);g=acb_series([r,1]).zeta()[1]
    B=acb.integral(lambda t,bit:((r-1)*t.log(analytic=bit)).exp()/(t.exp()-1),1,120)
    # Bound the tail at Re(s)=1/2 by twice exp(-120).
    H=abs(B)+arb(0,2*arb(-120).exp())
    p=15*H/(16*abs(g))
    q=120*zeta/abs((r-5)*g)
    print('Fixed population click probability',target.str(22))
    print('Simple zero',r.str(22))
    print('Oscillation lower bounds. Fixed',q.str(22),'unit moment',p.str(22))
    assert q>arb('10.5759') and p>arb('.0486856')
def clip(t):
    if t>=1:return arb(1)
    if t<=0:return arb(0)
    assert t>0 and t<1
    return t
def main():
    verify_constant()
    N=200000
    mu=sieve(N)
    pts=[1,2,3,4,5,8,10,12,16,20,24,32,50,64,80,100,128,200,256,512,1000,2000,4096,8192,16384,65536,100000,200000]
    v=arb(0)
    power=arb(0)
    count=0
    low=high=0.
    with open('inverse.csv','w') as f:
        wr=csv.writer(f);wr.writerow(['N','active','estimate','fixed_error','fixed_N4.5','burst_error','burst_N3.5','noise_bound'])
        for n in range(1,N+1):
            if mu[n]:
                v+=mu[n]*fixed(n)
                power+=mu[n]/(arb(2*n).exp()-1)
                count+=1
            if n not in pts:continue
            q=arb(1)/n
            lam=arb(15)/(16*n**4-1)
            assert (lam*n**4+(1-lam)/16-1).contains(0)
            true=lam*(-q).exp()+(1-lam)*arb(-2).exp()
            hot=sum(mu[j]/((q*j).exp()-1) for j in range(1,n+1) if mu[j])
            burst=clip(lam*hot+(1-lam)*power)-true
            signed=clip(v)-target
            vals=[v,signed,signed*n**4*arb(n).sqrt(),burst,burst*n**3*arb(n).sqrt()]
            assert all(z.rad()<arb('1e-26') for z in vals)
            wr.writerow([n,count,*[z.str(21,radius=False) for z in vals],count/1000])
            if n>=10:low=min(low,float(vals[2]));high=max(high,float(vals[2]))
            print(n,count,float(vals[2]),float(vals[4]),flush=True)
    assert low<-10.5759 and high>10.5759
if __name__=='__main__':main()
