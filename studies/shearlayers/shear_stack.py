# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0", "mpmath==1.4.1"]
# ///
"""Physical realization of the extremal ratio with reduced shear splitters. NumPy + mpmath."""
import numpy as np
import mpmath as mp
mp.mp.dps=60
for n in [1,2,3,4,5,7,10,16,24,32]:
    m=2*n+1; ix=np.arange(-n,n+1)
    x=2*np.pi*ix/m
    G=(-1.)**(n-abs(ix));G[n]=0.
    K=2/m*np.sum(1/np.cos(x[n+1:]/2))
    # Fourier synthesis of the even extremizer
    g=np.real(np.exp(1j*np.outer(ix,x))@G)/m
    for fraction in (.2,.9,.999):
        eps=fraction/K
        def factor(sign):
            a=g*eps*sign; a[n]+=1
            z=np.roots(a[::-1]); inside=z[abs(z)<1]
            assert len(inside)==n
            # Double precision root products suffered cancellation at 32 ticks.
            # Re-polish each root and multiply in higher precision.
            co=list(map(mp.mpf,a[::-1]))
            coeff=[mp.mpc(1)]
            for x in inside:
                r=mp.mpc(complex(x))
                for _ in range(6):
                    f,df=mp.polyval(co,r,derivative=True)
                    r-=f/df
                coeff=[b-r*c for b,c in zip([0]+coeff,coeff+[0])]
            assert max(abs(x.imag) for x in coeff)<1e-40
            v=np.array([float(x.real) for x in coeff])
            v/=v.sum()
            assert np.max(np.abs(np.convolve(v,v[::-1])-a))<1e-9
            return v
        p,q=factor(1),factor(-1)
        A=np.array([p+q,p-q])/2
        B=np.array([[1],[-1]])*A[:,::-1]
        def peel(A):
            factors=[]
            while A.shape[1]>1:
                v=A[:,-1]
                assert np.linalg.norm(v)>1e-12
                Q=np.outer(v,v)/(v@v)
                P=np.eye(2)-Q
                assert np.linalg.norm(Q@A[:,0])<1e-7
                A=P@A[:,:-1]+Q@A[:,1:]
                factors.append((P,Q))
            assert np.max(np.abs(A[:,0]-np.array([1.,0.])))<1e-7
            return factors[::-1]
        def evaluate(factors,t):
            u=np.array([np.ones_like(t),np.zeros_like(t)]).astype(complex)
            for P,Q in factors:u=P@u+(Q@u)*np.exp(-1j*t)
            return u
        t=np.r_[x,np.linspace(0,np.pi,1025)]
        U,V=[evaluate(peel(Y),t) for Y in (A,B)]
        err=np.abs(U[0]*V[1]-U[1]*V[0])
        want=np.abs(eps*g@np.exp(-1j*np.outer(ix,t)))
        assert np.max(abs(err-want))<1e-7
        assert abs(err[-1]/np.max(err[:m])-K)<1e-7
    print(n,'PASS',K)
