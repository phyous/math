# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy","scipy"]
# ///
"""Numerical checks of the analytic contrast. No assumption about zeros here."""
import csv
from math import gcd,exp,expm1,log,sqrt,pi
import numpy as np
from scipy.special import zeta
from survey import gaps
from fractions import Fraction as F

def chi(i):return [0,1,-1,-1,1][i%5]
def kernel(y):return max(0,.8-y)**2-3*max(0,.4-y)**2+2*max(0,.2-y)**2
def direct(X,lam):
    d=0
    for n in (2,3):
        for h in (1,2):
            H=tuple(F(h*j,5) for j in range(n))
            terms=[sum(max(float(g)-q/X,0)**2 for g in gaps(H,k)) for k in range(5) for q in range(X)]
            for q in range(1,X):
                # Exact geometric sum by period 5q. Zero alias cancels.
                v=sum(exp(-lam*a/q)*terms[a%5*X+q] for a in range(1,5*q+1) if gcd(a,q)==1)
                d+=(3-2*h)*lam*v/(-expm1(-5*lam))/(2*q)
    return d

def A(x):
    return np.exp(-x)*(-np.expm1(-x))*(-np.expm1(-2*x))/(-np.expm1(-5*x))
def sieve(n):
    a=np.ones(n+1,dtype='int8')
    prime=np.ones(n+1,dtype='bool')
    for j in range(2,n+1):
        if not prime[j]:continue
        a[j::j]*=-1
        a[j*j::j*j]=0
        prime[2*j::j]=False
    a[0]=0
    return a*np.array([chi(z) for z in range(n+1)])
def main():
    n=200000
    b=sieve(n)
    L=2*log((1+sqrt(5))/2)/sqrt(5)
    q=np.arange(1,n+1)
    out=[]
    for lam in [.5,1.,2.,5.]:
        coeff=A(lam/q)
        # A(x)=2x/5+O(x^3) near zero.
        final=lam*kernel(0)/2/L*(sum(coeff/q)+.4*lam*zeta(2,n+1))
        convolved=np.zeros(n+1)
        for d in np.flatnonzero(b):
            convolved[d::d]+=b[d]*coeff[:n//d]
        for X in [5,8,20,32,64,100,200,500,1000,2000,5000,20000,100000,200000]:
            y=q[:X]/X
            k=np.maximum(.8-y,0)**2-3*np.maximum(.4-y,0)**2+2*np.maximum(.2-y,0)**2
            obs=lam/2*np.sum(k*convolved[1:X+1]/q[:X])
            if X<=100 or X==200:
                v=direct(X,lam)
                assert abs(obs-v)<1e-10,(obs,v)
            out.append([lam,X,obs,final,(obs-final)*sqrt(X)])
        print(lam,'limit',float(final),'last contrast',float(obs),flush=True)
    with open('contrast.csv','w') as f:
        wr=csv.writer(f)
        wr.writerow(['rate','reciprocal_width','contrast','limit_estimate','scaled_remainder'])
        wr.writerows(out)
if __name__=='__main__':main()
