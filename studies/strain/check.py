# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0","scipy==1.18.1"]
# ///
"""Test the signed stress response in (10) on an actual compact pulse.

One path convolves the twice differentiated waveform, using the flux
derivative evaluated from a quintic exact difference rule. The second
uses the integrated square and its analytic multiplier. Both are
quadratures for the frozen PDE. Neither evolves the nonlinear flow.
"""
from math import log, pi, sqrt

import numpy as np
from scipy.special import roots_legendre

E=np.diag([1.,1.,-2.])/sqrt(6)


def stress(B,law):
    # sqrt(2)*tau=1, a=w
    z=(B*B).sum()
    g=1+z if law==1 else 1-(4/3)*z+z*z
    return 2*g*B


def projected(w,z,law):
    # n is the wave direction. Restrict to n^perp, in an orthonormal
    # frame u. Evaluate the full transverse derivative by differencing.
    x=sqrt(1-z*z)
    n=np.array([x,0,z])
    u=np.array([[z,0,-x],[0,1.,0]])
    A=w*E
    columns=[]
    for v in u:
        C=(np.outer(v,n)+np.outer(n,v))/2
        def diff(h):
            return u@(stress(A+h*C,law)-stress(A-h*C,law))@n
        h=0.125
        columns.append((45*diff(h)-9*diff(2*h)+diff(3*h))/(60*h))
    M=np.column_stack(columns)
    r=u@E@n
    assert abs(r[1])<1e-14 and max(abs(M[1,0]),abs(M[0,1]))<1e-10
    assert M[0,0]>0 and M[1,1]>0
    return M[0,0],r@r


def bump(u):
    return np.exp(-1/(1-u*u))


def rule(n):
    v,w=roots_legendre(n)
    return (1+v)/2,w/2


def response(w,law,raw,size):
    # chi(t) normalized bump(4t-2), gamma radial normalized bump(|x|).
    u,weights=roots_legendre(180+size)
    lag=(2-u)/4
    tw=weights*bump(u)
    tw/=tw.sum()
    dlog=-8*u/(1-u*u)**2
    ddlog=-32/(1-u*u)**2-128*u*u/(1-u*u)**3
    rad,rw=rule(80+size)
    rw=rw*bump(rad)*rad**2
    rw/=rw.sum()
    k,kw=rule(56+size)
    scale=36/sqrt(1+w**(2*law))
    k=k*scale
    kw=kw*scale
    fourier=np.sinc(np.outer(k,rad)/pi)@rw
    c=k[:,None]**2
    vals=0.
    for z,wt in zip(*rule(18+size//2)):
        if raw:
            d,beta=projected(w,z,law)
            source=ddlog+dlog**2+2*c*dlog+c*c
        else:
            beta=1.5*z*z*(1-z*z)
            g=1+w*w if law==1 else 1-(4/3)*w*w+w**4
            derivative=1 if law==1 else -4/3+2*w*w
            d=g+4*w*w*derivative*beta
            source=((1-d)*c)**2
        val=(np.exp(-d*c*lag)*source)@tw
        vals+=wt*beta*np.dot(kw*k**6*fourier**2,val)
    return vals/(2*pi*pi)


def sparse_tail():
    # Step majorant with jumps on triangular indices. Units normalize
    # s_1=r_1=1 and delta=1. Between jumps the raw admissible amplitudes
    # decay very fast. The comparison envelope must decay more slowly.
    from fractions import Fraction as F
    stride=F(1,2**16)
    stop=32*33//2
    jumps={1+i*(i+1)//2 for i in range(32)}
    k=0
    quotas=[]
    for j in range(1,stop+2):
        if j in jumps:
            k=j
        quotas.append(stride**(j-k))   # r_j h(s_j), s_j proportional to r_j^5
    n=1
    used=F()
    prev=F(2)
    e1=d2=F()
    for j in range(1,stop+1):
        b=min(F(1),quotas[j-1])
        e=b/n
        assert e<=quotas[j-1], "force exceeds rearranged allowance"
        d=e+prev/2
        assert 2*d>=prev and d>=e, "past regularity cannot fit in the comparison envelope"
        prev=d
        e1+=e
        d2+=d*d
        used+=b
        if used>=1:
            assert j in jumps and used<=2
            n+=1
            used=F()
    assert n==33 and e1>=sum(F(1,i) for i in range(1,33)) and d2<10
    print("pulse boxes",stop,"completed quota blocks",n-1,
          "amplitude sum",float(e1),"envelope square sum",float(d2))


def test():
    sparse_tail()
    for law in [1,2]:
        assert abs(response(0,law,True,24))<1e-10, "Newtonian pulse did not cancel"
    early=[]
    for law in [1,2]:
        for w in [.1,.5,sqrt(2/3),1.,sqrt(4/3),1.5,2.,4.,8.]:
            direct=response(w,law,True,40)
            square=response(w,law,False,40)
            coarse=response(w,law,False,24)
            print(law,round(w,7),direct,abs(direct-square),abs(coarse-square))
            assert direct>0, "signed terminal response lost positivity"
            assert abs(direct-square)<1e-8*direct, "projected pulse and squared filter disagree"
            assert abs(coarse-square)<1e-6*direct, "radial and angular quadrature resolution"
        # Extrapolate from small nonzero arguments using the raw waveform.
        def small(x):
            return response(x,law,True,36)/x**4
        early.append((4*small(.02)-small(.04))/3)
        late0=response(100,law,True,30)
        late1=response(200,law,True,30)
        exponent=1/(1-log(late1/late0,2))
        expected=1/8 if law==1 else 1/15
        print("early",early[-1],"large-argument strain exponent",exponent)
        assert abs(exponent-expected)<.0001, "large-strain response gives a different exponent"
    ratio=early[0]/early[1]
    claimed=9/16
    print("predicted II/I ratio of iterated logarithms",ratio)
    assert abs(ratio-claimed)<.00001, "threshold ratio differs from the pulse response"


if __name__=="__main__":
    test()
