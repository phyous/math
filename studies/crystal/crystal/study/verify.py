# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy>=2","sympy>=1.13"]
# ///
"""Exact determinant and residue algebra plus independent Bloch matrix tests.
   Run: uv run verify.py. Data and normalization are documented in README.md.
"""
from collections import defaultdict
import json
import math
from pathlib import Path
import numpy as np
import sympy as sy

bonds=json.loads(Path(__file__).with_name('bonds.json').read_text())
assert len(bonds)==24

def determinant():
    # Sparse Laurent polynomials in (E, exp(ikx),exp(iky),exp(ikz)).
    matrix=[{i:(1,(1,0,0,0))} for i in range(12)]
    for i,j,a,b,c in bonds:
        assert i<j and j not in matrix[i]
        matrix[i][j]=(-1,(0,a,b,c))
        matrix[j][i]=(-1,(0,-a,-b,-c))
    assert all(len(row)==5 for row in matrix)
    curr={0:{(0,0,0,0):1}}
    for row in matrix:
        nxt=defaultdict(lambda:defaultdict(int))
        for mask,poly in curr.items():
            for col,(coeff,expo) in row.items():
                if mask&(1<<col):continue
                signed=coeff*(-1)**((mask>>(col+1)).bit_count())
                target=nxt[mask|(1<<col)]
                for powers,val in poly.items():
                    target[tuple(a+b for a,b in zip(powers,expo))]+=signed*val
        curr=nxt
    poly=curr[4095]
    E,x,y,z=sy.symbols("E x y z")
    W=[2+r+1/r for r in (x,y,z)]
    s=E-1
    expected=(E+2)**4*(((s*s-3)**2-sum(W))**2-s*s*sy.prod(W))
    # Multiply both sides by (xyz)^2 to clear Laurent denominators.
    P=sy.Poly(sy.expand((x*y*z)**2*expected),E,x,y,z).as_dict()
    Q={(e,i+2,j+2,k+2):v for (e,i,j,k),v in poly.items() if v}
    assert Q==P
    print('Exact Laurent determinant verified, nonzero coefficients',len(P))

def residues():
    p,q,a,t,u,r,s=sy.symbols('p q a t u r s',real=True,positive=True)
    # Cotangent Jacobian, angular function f, and change p=x+y, q=x-y.
    x=(p+q)/2
    y=(p-q)/2
    measured=p/(2*(1+x*x+x*y+y*y)*(1+x*x)*(1+y*y))
    denom=((q+p)**2+4)*((q-p)**2+4)*(q*q+4+3*p*p)
    assert sy.cancel(measured-32*p/denom)==0
    I=sy.I
    # Poles at q=+-p+2i and i sqrt(4+3p^2).
    R=sum(1/((4*I)*((q+sig*p)**2+4)*(q*q+4+3*p*p)).subs(q,sig*p+2*I)
          for sig in (1,-1))
    Z=sy.expand((((q+p)**2+4)*((q-p)**2+4)).subs(q,I*a)).subs(a**4,(4+3*p**2)**2).subs(a**2,4+3*p**2)
    Z=sy.cancel(Z)
    R+=1/(2*I*a*Z)
    target=((p*p-2)/(p*p+4)+1/a)/(16*p*p*(p*p+1))
    assert sy.cancel(2*I*R-target)==0
    rational=sy.log(t+1)-sy.log(t)/2-sy.log(t+4)/2
    radical=sy.log((u-2)/(u+2))/2-sy.log((u-1)/(u+1))
    assert sy.cancel(sy.diff(rational,t)-(t-2)/((t+4)*t*(t+1)))==0
    assert sy.cancel(sy.diff(radical,u)-6/((u*u-4)*(u*u-1)))==0
    # Exponentiate twice the combined primitive, eliminate u^2-4 = 3t.
    H=(t+1)**2/(t*(t+4))*(u-2)/(u+2)*((u+1)/(u-1))**2
    H=sy.cancel(H.subs(t,(u*u-4)/3))
    assert sy.limit(H,u,2,dir='+')==sy.Rational(27,64)
    assert sy.limit(H,u,sy.oo)==1
    print('Residues and endpoint factors verified, exp(2 integral) = 64/27')

def bloch(k):
    phase=np.exp(1j*(k@np.array(bonds)[:,2:].T))
    i,j=np.array(bonds)[:,:2].T
    out=np.zeros((len(k),12,12),complex)
    out[:,i,j]=phase
    out[:,j,i]=phase.conj()
    return out

def derivatives(k):
    edge=np.array(bonds)
    phase=np.exp(1j*(k@edge[:,2:].T))
    d=1j*phase[...,None]*edge[None,:,2:]
    out=np.zeros((len(k),12,12,3),complex)
    i,j=edge[:,:2].T
    out[:,i,j,:]=d
    out[:,j,i,:]=d.conj()
    return out

def velocity(k,E):
    eigen,vec=np.linalg.eigh(bloch(k))
    idx=np.argmin(abs(eigen-E),axis=1)
    selected=vec[np.arange(len(k)),:,idx]
    assert np.max(abs(eigen[np.arange(len(k)),idx]-E))<3e-11
    return np.einsum('bi,bija,bj->ba',selected.conj(),derivatives(k),selected).real

def independent_planes():
    # Recover the four roots from numeric samples of det(E-H) only.
    # All Laurent exponents along each axis lie in [-2,2] by the exact determinant.
    rng=np.random.default_rng(7612)
    ang=rng.uniform(0.27,2.76,(250,2))
    ang=ang[abs(ang[:,0]-ang[:,1])>0.24][:100]
    for E in [0,2]:
        k=np.empty((len(ang),5,3))
        k[:,:,:2]=ang[:,None,:]
        k[:,:,2]=2*np.pi*np.arange(5)/5
        det=np.linalg.det(E*np.eye(12)-bloch(k.reshape(-1,3))).reshape(len(k),5)
        coeff=np.fft.fft(det,axis=1)/5
        roots=np.array([np.roots(a[[2,1,0,4,3]]) for a in coeff])
        assert np.max(abs(abs(roots)-1))<1.e-8
        expect=np.stack([np.exp(1j*(s*ang[:,0]+t*ang[:,1])) for s in [-1,1] for t in [-1,1]],axis=1)
        dist=abs(roots[:,:,None]-expect[:,None,:])
        err=max(dist.min(axis=1).max(),dist.min(axis=2).max())
        assert err<1.e-8
        print('E=%d recovered %d roots by Fourier interpolation, max distance %.2g'%(E,roots.size,err))

def quadrature(n,E):
    # Independent Hellmann-Feynman velocities. Four solutions over each kx,ky.
    # Average the reflected triangle 0<ky<kx<pi via kx=pi*u and ky=pi*u*v.
    x,w=np.polynomial.legendre.leggauss(n)
    u=(x[:,None]+1)/2
    v=(x[None,:]+1)/2
    a,b=np.broadcast_arrays(u*np.pi,u*v*np.pi)
    measure=u*w[:,None]*w[None,:]/2
    out=np.zeros((3,3))
    for sig,tau in [(-1,-1),(-1,1),(1,-1),(1,1)]:
        k=np.stack([a,b,sig*a+tau*b],axis=-1).reshape(-1,3)
        speed=velocity(k,E)
        assert np.max(np.ptp(abs(speed),axis=1))<2e-7
        out+=np.einsum('bi,bj,b->ij',speed,speed,measure.ravel()/abs(speed[:,2]))/(24*np.pi)
    # The reflected copies of the integration domain cancel off-diagonal entries.
    return out[2,2]

if __name__=='__main__':
    determinant();residues();independent_planes()
    exact=math.log(4/3)/(4*math.pi**2)
    print('predicted %.15f'%exact)
    for E in (0,2):
        for n in (6,10,16,24):
            val=quadrature(n,E)
            print('E=%d  order %d  %.15f  abs err %.3g'%(E,n,val,abs(val-exact)))
        assert abs(val-exact)<2e-12
