# /// script
# requires-python = ">=3.10"
# dependencies = ["mpmath"]
# ///
"""High-precision character, second-order and parity tests. No search for zeros."""
import mpmath as m
from math import gcd
m.mp.dps=55

def char(q):
    if q==5:return [0,1,-1,-1,1]
    if q==8:return [0,1,0,-1,0,-1,0,1]
    if q==12:return [0,1,0,0,0,-1,0,-1,0,0,0,1]
    if q==7 or q==9:
        t=(3 if q==7 else 2)
        u=[0]*q
        for j in range(6):u[t**j%q]=m.expjpi(2*m.mpf(j%3)/3)
        return u
    raise ValueError()
def h(r,b,s):
    x=m.mpf(r%b)/b
    return (1-x)**(s+2)+(x**(s+2) if x else 0)
def K(chi,k,s):
    q=len(chi)
    return sum(m.conj(chi[r%q])*h(r,q*k,s) for r in range(q*k))
def C(n,j):
    if n==1:return m.mpf(0)
    if j==2:return m.mpf(n)
    g=m.pi/(2*n)
    return m.cot(g)*m.pi/2 if j==1 else 3*m.cot(g)-m.cot(3*g)
def mobius(n):
    out=[0,1]+[0]*(n-1)
    for j in range(1,n+1):
        for k in range(2*j,n+1,j):out[k]-=out[j]
    return out
def verify():
    s=m.mpc('-.232','1.5')
    n=96;mu=mobius(n)
    div=[[j for j in range(1,v+1) if v%j==0] for v in range(n+1)]
    A={j:[0]+[sum(mu[d]*C(k//d,j) for d in div[k]) for k in range(1,n+1)] for j in [1,2,3]}
    biggest=0;count=0
    for q in [5,7,8,9,12]:
        chi=char(q)
        for ell in [2,3,5,7,11]:
            if q%ell==0:continue
            b=q*ell
            ka=K(chi,ell,s);kb=K(chi,1,s)
            hh=[h(i,b,s) for i in range(b)]
            lhs=[sum(m.conj(chi[r%q])*hh[(k*r)%b] for r in range(b)) for k in range(n+1)]
            c=lambda k:chi[k%q]
            for j in A:
                # Multiply the directly projected series by
                # (1-chi(ell) ell^-z) L(z,chi) before comparing coefficients.
                def term(v):
                    return sum(lhs[d]*A[j][d]*c(v//d) for d in div[v])
                for k in range(1,n+1):
                    l=term(k)
                    y=ka*c(k)*C(k,j)
                    if k%ell==0:
                        l-=c(ell)*term(k//ell)
                        y+=-ka*c(k)*C(k,j)+ell*kb*c(k//ell)*(C(k,j)-C(k//ell,j))
                    biggest=max(biggest,abs(l-y));count+=1
        tau=sum(m.conj(chi[r])*m.expjpi(2*m.mpf(r)/q) for r in range(q))
        asym=tau*(s+2)*m.dirichlet(2,chi)/m.pi**2
        vals=[float(abs(k*K(chi,k,s)/asym-1)) for k in [13,43,307]]
        assert vals[-1]<.01
        print('conductor',q,'relative errors at 13,43,307',vals)
    assert biggest<m.mpf('1e-43')
    print(count,'projected coefficients. Max error',m.nstr(biggest,6))
    # Parity transform for the opposite pair.
    for j in A:
        for k in range(1,n+1):
            r=A[j][k] if k%2==0 else 0
            if k%2==0 and k//2%2:r+=A[j][k//2]
            expected=sum(mu[d]*C(k//d,j) for d in div[k] if (k//d)%2==0)
            assert abs(r-expected)<m.mpf('1e-45')
    print('opposite parity identities passed')
    val= m.pi/(25*m.dirichlet(1,char(5)))
    print('mixed clock 2p residue magnitude for fifths',m.nstr(val,18))
if __name__=='__main__':verify()
