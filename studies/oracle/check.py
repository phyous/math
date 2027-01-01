# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.6.0"]
# ///
"""Finite checks. No finite Gaussian experiment proves a uniform threshold."""
import os
for key in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","VECLIB_MAXIMUM_THREADS","MKL_NUM_THREADS"):
    os.environ[key]="1"
from fractions import Fraction as F
from itertools import product
from math import prod
import numpy as np


def fourth_moments():
    # Ternary Gauss-Hermite = sqrt(3) times 0, -1, 1 with probabilities 4/6,1/6,1/6.
    # An exact tensor rule for these polynomials, including rotated covariances.
    nodes=identities=0
    for d,p in [(2,1),(2,2),(2,3),(3,1),(3,2),(4,1),(4,2)]:
        scale=F(1,19)
        # Full-rank noncommuting example, rational on every node.
        mat=np.fromfunction(lambda i,j: np.minimum(i,j)+1,(d,d),dtype=int)+np.eye(d,dtype=int)
        s2=mat@mat
        s3=s2@mat
        s4=s2@s2
        totals=np.zeros((4,d),np.int64)
        for raw in product((-1,0,1),repeat=p*d):
            y=np.array(raw,dtype=np.int64).reshape(p,d)
            u=y@mat
            v=y@s2
            z=u@y.T
            f=v@y.T
            w=4**raw.count(0)
            totals+=w*np.stack(((v*u).sum(0),(u*u).sum(0),
                                 (v*(z@u)).sum(0),(u*(f@u)).sum(0)))
            nodes+=1
        for i in range(d):
            for j,(power,rhs) in enumerate([
                  (3,p*s3[i,i]),(2,p*s2[i,i]),
                  (4,p*np.trace(mat)*s3[i,i]+p*(p+1)*s4[i,i]),
                  (4,p*np.trace(s2)*s2[i,i]+p*(p+1)*s4[i,i])]):
                val=F(int(totals[j,i])*(3 if j<2 else 9),6**(d*p))*scale**power
                assert val==int(rhs)*scale**power
                identities+=1
    print("Exact tensor nodes, Gaussian identities",nodes,identities)


def sharp_controls():
    # Rigorous using 1-2x <= (1+x)^-2 <= min(1,1-2x+3x^2) for x>=0.
    count=0
    for n in (20,40,80,160):
        for lam in (10**8,10**9,10**10):
            a=lam*(1+F(1,4*(n-2)))
            assert (n+1)/a**2-2*(n+1)*(n+3)/a**3 > F(n,lam**2)
            count+=1
            for c in (1,F(5,4)):
                b=lam*(1+F(c,n-1))
                assert 1-2*(n+1)/b > 1-F(2*n,lam)+F(3*n*(n+2),lam**2)
                count+=1
    print("Exact one-dimensional negative controls",count)


def matrices(w,t):
    s=np.linalg.inv(w+np.diag(t))
    s2=s@s
    return (s,s2,np.einsum("...ij,...ji->...",w,s2),
            t*t*np.diagonal(s2,axis1=-2,axis2=-1))


def paired_matrix_tests(rng):
    roots,weights=np.polynomial.legendre.leggauss(22)
    checked=separated=0
    for d in range(1,9):
        for n in (d+2,2*d+5,11*d):
            for scale in (1e-3,1.,1e3):
                t=n*scale*np.exp(rng.uniform(-2,2,d))
                delta=.15
                x=rng.normal(size=(n+1,d))
                w=x[:-1].T@x[:-1]
                w1=x.T@x
                s0,s02,var0,bias0=matrices(w,t/(1+delta))
                s,s2,var,bias=matrices(w,t)
                t1,t12,var1,bias1=matrices(w1,t)
                di=np.diag(s2-t12)
                ca=di.copy()
                cb=di.copy()
                wrong=di.copy()
                for point,weight in zip(roots,weights,strict=True):
                    rho=1+delta*(point+1)/2
                    j,j2,_,_=matrices(w,t/rho)
                    deriv=2*np.diag(j2@w@j)*weight*delta/2
                    ca-=deriv/rho**3
                    cb-=deriv/rho**2
                    wrong-=deriv/rho
                assert np.allclose(ca*t*t,bias0-bias1,atol=3e-10,rtol=1e-8)
                assert abs(np.trace(s-t1)-t@cb-(var0-var1))<2e-10
                if np.max(np.abs(wrong*t*t-(bias0-bias1)))>1e-6:
                    separated+=1
                checked+=d+1
    assert separated>42
    print("Penalty integral identities, wrong-power detections",checked,separated)


def tune(n,t,c=.75):
    # Solve monotone fixed point by bisection independently of the risk calculations.
    lo=n-1-len(t)
    hi=n-1
    for _ in range(70):
        mid=(lo+hi)/2
        if n-1-len(t)+(t/(t+mid)).sum()>mid:
            lo=mid
        else:
            hi=mid
    return 1+c/hi


def risk_trials(rng):
    # Actual matrix regressions under paired Wishart draws. No use of (10).
    checked=draws=0
    min_ratio=1e8
    for n,t in (
        (30,[.1,1,2,17,120]),
        (55,[2,9,40,90,200,500,2000]),
        (26,[3]*6+[30]*3+[300]*2),
        (34,[500,1000,2500,4000]),
        (29,[.01,.1,.3,1,3,9,27,81,500]),
    ):
        t=np.array(t)
        d=len(t)
        factors=(tune(n,t),1+1/n)
        stats=[]
        for _ in range(40):
            size=512
            # For very large penalties use all deletions of the same sample
            # to reduce Monte Carlo noise in a small second-order difference.
            if t.min()>10*n:
                x=rng.standard_normal((size,n+1,d))
                w1=x.transpose(0,2,1)@x
                w=w1[:,None,:,:]-x[:,:,:,None]*x[:,:,None,:]
                _,_,v,b=matrices(w,t)
                v,b=v.mean(1),b.mean(1)
            else:
                # Bartlett draws of W_n. Append one independent N(0,I) row.
                q=np.tril(rng.standard_normal((size,d,d)),-1)
                ii=np.arange(d)
                q[:,ii,ii]=np.sqrt(rng.chisquare(n-ii,(size,d)))
                w=q@q.transpose(0,2,1)
                extra=rng.standard_normal((size,1,d))
                w1=w+extra.transpose(0,2,1)@extra
                _,_,v,b=matrices(w,t)
            diffs=[]
            for factor in factors:
                _,_,v1,b1=matrices(w1,factor*t)
                diffs.append(np.r_[np.mean(b-b1,axis=0),np.mean(v-v1)])
            stats.append(diffs)
            draws+=size
        stats=np.asarray(stats)
        z=stats.mean(0)/stats.std(0,ddof=1)*np.sqrt(len(stats))
        min_ratio=min(min_ratio,z.min())
        checked+=z.size
        print("d,n,smallest drop/empirical SE",d,n,round(float(z.min()),2))
    assert min_ratio>4
    print("Gaussian matrix pairs, coefficient comparisons",draws,checked)


if __name__=="__main__":
    rng=np.random.default_rng(251109)
    fourth_moments()
    sharp_controls()
    paired_matrix_tests(rng)
    risk_trials(rng)
