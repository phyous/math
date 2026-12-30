# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy>=2","sympy>=1.13"]
# ///
"""Velocity at the middle crossing from the *projected* Bloch derivative."""
from math import pi,atanh,sqrt
import numpy as np
from verify import bloch,derivatives

def check(n):
    x,w=np.polynomial.legendre.leggauss(n)
    u,v=np.meshgrid((x+1)*pi/4,(x+1)*pi/4)
    U,V=u.ravel(),v.ravel()
    r=np.stack([np.sin(U),np.cos(U)*np.sin(V),np.cos(U)*np.cos(V)],axis=-1)
    k=2*np.arcsin(r*sqrt(3)/2)
    measure=np.outer(w,w).ravel()*(pi/4)**2
    J=3*np.cos(U)**2*np.cos(V)/np.prod(np.cos(k[:,:2]/2),axis=1)
    E,W=np.linalg.eigh(bloch(k))
    mask=abs(E-1)<1.e-10
    assert (mask.sum(axis=1)==2).all()
    Q=W.transpose(0,2,1)[mask].reshape(-1,2,12).transpose(0,2,1)
    Vz=derivatives(k)[...,2]
    slopes=np.linalg.eigvalsh(Q.conj().transpose(0,2,1)@Vz@Q)
    assert np.max(abs(slopes.sum(axis=1)))<1.e-12
    return [(J*measure)@(abs(slopes)**p).sum(axis=1)/(12*pi**3) for p in (-1,1)]

if __name__=='__main__':
    ref=[sqrt(3)/(3*pi*pi),(2*atanh(sqrt(3)/2)-sqrt(5)*atanh(sqrt(3/5)))/(6*pi*pi)]
    print('exact DOS and transport',ref)
    for n in [8,12,16,24,32]:
        obs=check(n)
        print(f'{n}: {obs[0]:.14f} {obs[1]:.14f}  max error {max(abs(np.array(obs)-ref)):.2g}')
    assert max(abs(np.array(obs)-ref))<2.e-12
