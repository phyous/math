# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy>=2"]
# ///
"""Check singular coefficients numerically by coarea at OFF-critical energies.
Works from the dispersive polynomial. No fitting to the singular energy value.
The calculation is a floating-point diagnostic, not an interval certificate.
"""
import numpy as np
from math import pi, log

def quadrature(e,order):
    s=1+e; h=e*(2+e)
    def toangle(X):return np.arcsin(np.sqrt(X/4))
    def Y(x):return 4-x*x
    def angle(z):return np.arccos(np.clip(z/2,0,1))
    outer=[0,4,h,h/(1+np.sqrt(1-s*s/4)),h/(1-np.sqrt(1-s*s/4)),4*h/s**2,
           Y(2*s-h),Y(2*s+h),e*e*(s+3)/2,(s+1)*(4-e*e)/2]
    outer=[0,pi/2]+[toangle(x) for x in outer if 0<x<4]
    for scale in (abs(e),np.sqrt(abs(e))):
        outer+=[z for z in (scale*2**i for i in range(-1,14)) if z<pi/2]
        outer+=[pi/2-z for z in (scale*2**i for i in range(-1,14)) if z<pi/2]
    outer=np.unique(outer)
    # Endpoint transformation concentrates nodes near square-root singularities.
    node,w=np.polynomial.legendre.leggauss(order)
    a=(np.sin(node*pi/2)+1)/2
    weight=np.cos(node*pi/2)*w*pi/4
    A=(outer[:-1,None]+np.diff(outer)[:,None]*a).ravel()
    wa=(np.diff(outer)[:,None]*weight).ravel()
    X=4*np.sin(A)**2; x=2*np.cos(A)
    slope=s*s*X/4-h
    b0=toangle(np.clip(h*(X-h)/slope,0,4))
    R=np.sqrt(np.maximum(0,h*(h-X)))
    inner=[np.zeros_like(A),A,b0]
    for t in [-1,1]:
        for u in [-1,1]: inner.append(angle(t*s*x+u*R))
    for base in [np.sqrt(abs(e)), abs(e)]:
        for j in range(-1,15):
            q=base*(2**j)
            if q<pi/2:inner+=[np.full_like(A,q),A-q]
    inner=np.sort(np.clip(np.stack(inner,axis=1),0,A[:,None]),axis=1)
    i,j=np.nonzero(np.diff(inner,axis=1)>1e-13)
    widths=inner[i,j+1]-inner[i,j]
    B=inner[i,j,None]+widths[:,None]*a
    measure=wa[i,None]*widths[:,None]*weight
    Y=4*np.sin(B)**2; y=2*np.cos(B)
    Q=h*(h-X[i,None])+slope[i,None]*Y
    mask=Q>0
    fmid=-s*x[i,None]*y/2
    sq=np.sqrt(np.maximum(0,Q))
    total=0; rho=0
    for sg in [-1,1]:
        z=fmid+sg*sq
        denom=abs(4*s*(s*s-3)-x[i,None]*y*z)
        Z=4-z*z
        active=mask&(Z>0)&(denom>0)
        f=sq[active]*np.sqrt(Z[active])/denom[active]
        total+=np.sum(measure[active]*f)
        rho+=np.sum(measure[active]/f)
    factor=2/(pi/2)**2/(12*pi)
    return total*factor,rho*factor

if __name__=='__main__':
    exact=log(4/3)/(4*pi*pi)
    print("cusp diagnostic, T is per site per direction")
    print("order   e      T(2+e)         T(2-e)         even DOS      DOS slope     transport slope")
    for n in (10,18,26):
        last=None
        for e in (0.02,0.01,0.005,0.0025,0.00125,0.000625,0.0003125):
            Tp,rp=quadrature(e,n)
            Tm,rm=quadrature(-e,n)
            rho=(rp+rm)/2
            dif=(Tp-Tm)/(2*e)
            out=f"{n:2d} {e:10.7f}  {Tp:.11f}  {Tm:.11f}  {rho:.8f}"
            if last:
                ar=(rho-last[0])/log(2)
                at=(dif-last[1])/log(2)
                out+=f"    {ar:.8f}   {at:.8f}"
            print(out,flush=True)
            last=rho,dif
    print("predicted slopes",1/pi**2,-1/(12*pi**2))
