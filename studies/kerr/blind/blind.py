"""Exact quadrupolar angular momentum flux at fixed b=q v^2 through O(v)."""
from fractions import Fraction as F
from math import comb
from functools import lru_cache
from pathlib import Path
import json
N=9

# Laurent polynomials b^k v^l u^j d^h with u=1+e cos(chi), d=sqrt(1-e^2).
# Truncate modulo b^(N+1) and v^2.
class P(dict):
    def __init__(self,x=0):
        if isinstance(x,dict):
            super().__init__((k,f) for k,f in x.items() if f)
        elif x:
            super().__init__({(0,0,0,0):F(x)})
    def __add__(self,z):
        r=dict(self)
        for k,c in P(z).items():r[k]=r.get(k,0)+c
        return P(r)
    __radd__=__add__
    def __sub__(self,z):return self+(-z)
    def __rsub__(self,z):return (-self)+z
    def __neg__(self):return P({k:-c for k,c in self.items()})
    def __mul__(self,z):
        if not isinstance(z,P):return P({k:c*z for k,c in self.items()})
        r={}
        for (k,l,j,h),a in self.items():
            for (q,t,m,n),c in z.items():
                if k+q>N or l+t>1:continue
                E=(k+q,l+t,j+m,h+n)
                r[E]=r.get(E,0)+a*c
        return P(r)
    __rmul__=__mul__
    def __pow__(self,n):
        if n==0:return P(1)
        if n==1:return self
        if len(self)==1 and n==int(n):
            (k,l,j,h),a=next(iter(self.items()))
            return P({(k*n,l*n,j*n,h*n):a**n}) if k*n<=N and l*n<=1 else P()
        # Binomial series, constant term unity.
        f=self-1
        assert all(k>0 for k,l,j,h in f)
        r=t=P(1)
        for k in range(1,N+1):
            t=t*f*F(n-k+1,k)
            if not t:break
            r=r+t
        return r
    def du(self):
        return P({(k,l,j-1,h):a*j for (k,l,j,h),a in self.items() if j})
    def avg(self):
        r={}
        for (k,l,j,h),a in self.items():
            for (_,_,_,m),c in mean_u(j).items():
                E=(k,l,0,h+m)
                r[E]=r.get(E,0)+a*c
        return P(r)

b,v,u,d = [P({tuple(int(i==j) for i in range(4)):F(1)}) for j in range(4)]
s=d**2
@lru_cache(None)
def mean_u(j):
    # zero Fourier harmonic of u^j, u=1+e(z+1/z)/2
    if j==-2:return d**-3
    if j==-1:return d**-1
    assert j>=0,j
    a=P()
    for n in range(j//2+1):
        c=F(comb(j,2*n)*comb(2*n,n),4**n)
        a+=P({(0,0,0,2*i):c*(-1)**i*comb(n,i) for i in range(n+1)})
    return a

# Dimensionless time T=v^3 t/M, angular momentum H=v L_z/M.
H0=(1+(4-2*s)*b**2+s**2*b**4)**F(1,2)
H=H0-v*b*(4-s+s**2*b**2)
B=b**2-2*v*b*H0
D=1-(s+2*u)*B
V=u**4*(2*u-s-u**2)*D # (du/dT)^2
acc=V.du()*F(1,2)
W=1+b**2*u**2
invW=W**-1
h=H+2*v*b*u
Omega=u**2*h*invW
weight=u**-2*D**F(-1,2)
period=d**3*weight.avg()

def angular(m,A,B):
    # amplitude R^m exp(i m phi)(A+i u_dot B), R^2=W/u^2
    L=-m*u**-1*invW # d ln(R^m)/du
    om=m*Omega
    def grad(A):return A.du()+L*A
    def odd(A,B): # derivative in form (u_dot a+i c)
        return grad(A)-om*B,V*grad(B)+acc*B+om*A
    def even(a,c): # derivative in form (A+i u_dot B)
        return V*grad(a)+acc*a-om*c,grad(c)+om*a
    A2,B2=even(*odd(A,B))
    a3,c3=odd(A2,B2)
    return W**m*u**(-2*m)*(A2*c3-V*B2*a3)
mass=F(1,32)*angular(2,P(1),P(0))
current=F(1,36)*angular(1,v*h-F(3,2)*b+F(1,2)*v*b**2*Omega,F(1,2)*v*b**2*u**-1*invW)
num=(mass+current)*weight
assert min(j for k,l,j,h in num)>=0
flux=num.avg()*period**-1
assert all(l==k%2 and j==0 and (h%2==0 or h>=3) for k,l,j,h in flux)
def split(k,offset):
    # polynomial in x=e^2 multiplying d^offset
    a={}
    for (q,l,j,h),c in flux.items():
        if q!=k or (h-offset)%2:continue
        n=(h-offset)//2
        for i in range(n+1):a[i]=a.get(i,0)+c*(-1)**i*comb(n,i)
    return {i:c for i,c in sorted(a.items()) if c}

def series(k,through=26):
    A,C=split(k,0),split(k,3)
    out=[]
    z=[F(1)]
    for j in range(through//2+1):
        out.append(A.get(j,F(0))+sum(c*z[j-i] for i,c in C.items() if i<=j))
        z.append(z[-1]*(j-F(3,2))/(j+1))
    return {str(2*j):str(c) for j,c in enumerate(out)}

if __name__=='__main__':
    forms={}
    for k in range(N+1):
        forms[str(k)]={name:{str(2*i):str(c) for i,c in split(k,h).items()} for h,name in [(0,'P'),(3,'Q')]}
        print(k,forms[str(k)])
    print(series(9))
    doc=dict(convention='signed coefficient of q^9 v^19 inside the brackets of the angular momentum flux; integer keys are exponents of eccentricity',coefficients=series(9),closed_form='P(e)+(1-e^2)^(3/2) Q(e), signed; outer key k denotes q^k v^(2k + k%2)',leading_spin=forms)
    Path(__file__).with_name('predictions.json').write_text(json.dumps(doc,indent=2)+'\n')
