# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0", "scipy==1.18.1"]
# ///
"""Nonradial screened Green tests on R² x circle, lambda=1.

Compute the kernel by translating the Euclidean kernel over the deck
group. Test the gradient-square identity away from the pole and integrate
both weighted and unweighted observations via cross sections. Numerical.
"""
from math import cosh, exp, log, pi, sinh, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import i1, lambertw, roots_legendre


def kernel(r):
    return np.exp(-r)/(4*pi*r)


def grad_sum(t,z,period,n):
    # t is the circle coordinate, z the planar radius.
    a=t+period*np.arange(-n,n+1)
    r=np.hypot(a,z)
    H=kernel(r)
    d=-H*(1+1/r)/r
    return H.sum(),d@a,d.sum()*z,np.exp(-r).sum()


def reading(R,L,n,m):
    level=kernel(R)
    end=L/2
    if grad_sum(end,0,L,n)[0]<level:
        end=brentq(lambda t: grad_sum(t,0,L,n)[0]-level,1e-9,end)
    def integrate(f,a,b):
        if a==b:
            return np.zeros(3)
        x,w=roots_legendre(m)
        return (b-a)/2 * np.dot(w,[f(t) for t in (a+b)/2+x*(b-a)/2])
    def tail(t):
        # 2 pi int_z^infty s G(s,t) ds times two by reflection.
        return [grad_sum(t,0,L,n)[3],0,0]
    def active(t):
        z=brentq(lambda s: grad_sum(t,s,L,n)[0]-level,0.,3*R+20)
        _,gt,gz,F=grad_sum(t,z,L,n)
        # N=e^{x1} integrated over each disk, then both sides.
        W=4*pi*z*i1(z)
        # Outward Green flux on the same level from the two slopes.
        return [F,W,4*pi*z*(gt*gt+gz*gz)/(-gz)]
    F,W,flux=integrate(active,0,end)+integrate(tail,end,L/2)
    assert abs(F/flux-1)<1e-8
    F0=(1+R)*exp(-R)
    W0=4*pi*(R*cosh(R)-sinh(R))
    V0=4*pi*R**3/3
    a=min(L/2,R)
    V=2*pi*(a*R*R-a**3/3)
    delta=1-F/F0
    rhs=delta*(V0+F0/level)
    assert 0<delta<1 and W>W0
    assert V0-V<=rhs+1e-9, "cylinder lost more volume than the proposed bound"
    return delta,W/W0-1,(V0-V)/rhs


def local(p,L):
    x=np.repeat(p[None,:],161,axis=0)
    x[:,2]+=L*np.arange(-80,81)
    r=np.linalg.norm(x,axis=1)
    H=kernel(r)
    b=lambertw(1/(4*pi*H.sum())).real
    g=-H*(1+1/r)
    u=x/r[:,None]
    G1=g@u
    G2=np.eye(3)*(g/r).sum()+u.T@((H-3*g/r)[:,None]*u)
    hp=-kernel(b)*(1+1/b)
    hpp=kernel(b)-2*hp/b
    v=G1/hp
    Z=v@v
    Hess=(G2-hpp*np.outer(v,v))/hp
    T=Hess-(Z*np.eye(3)-np.outer(v,v))/b
    return 1-Z,b,v,T


def bochner(p,L):
    # Cartesian fourth-order differences of the gradient deficit.
    h=.001
    e,b,v,T=local(p,L)
    assert 0<e<1 and 0<b<np.linalg.norm(p)
    B=b/(1+b)
    assert abs(np.trace(T)+B*e)<1e-11
    grad=[]
    lap=0
    for u in np.eye(3):
        a,c,d,f=[local(p+j*h*u,L)[0] for j in (-2,-1,1,2)]
        grad.append((a-8*c+8*d-f)/(12*h))
        lap+=(-a+16*c-30*e+16*d-f)/(12*h*h)
    D=1/b+B
    P=2/(1+b)+1/(1+b)**2
    residual=.5*lap-D*np.dot(v,grad)-P*(1-e)*e+np.sum(T*T)
    assert abs(residual)<1e-6, "nonradial Bochner balance fails"
    return abs(residual)


def flat(Lambda):
    def mass(r):
        a=sqrt(Lambda)
        G=exp(-a*r)/(4*pi*r)
        return 4*pi*r*r*G*G*sinh(a*r)/(a*r)
    integral,err=quad(mass,0,48/sqrt(Lambda),epsabs=1e-13,epsrel=1e-13)
    claimed=log(3)/(8*pi*sqrt(Lambda))
    assert abs(integral-claimed)<1e-11 and err<1e-11, "flat three-dimensional integral"


if __name__=="__main__":
    for a in (.1,1.,30.):
        flat(a)
    for L in [1.,2.,4.]:
        errors=[bochner(np.array([s,.27,t*L]),L)
                for s in [.3,.77,1.2,2.1] for t in [.11,.29,.48]]
        rows=[]
        for R in [.2,.4,.7,1.15,1.8,3.,5.,12.]:
            a=reading(R,L,55,48)
            b=reading(R,L,80,96)
            assert np.max(np.abs(np.subtract(a,b)))<5e-8
            rows.append(b)
        assert all(x[0]<y[0] for x,y in zip(rows,rows[1:]))
        print("period",L,"max local error",max(errors),"last delta, W/W*-1, gap/bound",rows[-1])
