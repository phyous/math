# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath==1.4.1", "python-flint==0.9.0"]
# ///
"""Finite-radius, continuum minimax bounds for the single-wavelength ideal model.
Run from any directory with python -B coronagraph.py. No file/network inputs.
See coronagraph.md. The proposal solver is deliberately outside the proof.
"""
from math import factorial,comb
import mpmath as mp
from flint import arb,ctx
mp.mp.dps=65
ctx.prec=324
N,M,K=24,8,14
def block(m,exact):
    return [n for n in range(m,N+1,2) if not exact or n>=4]
def c(n,sqrt):
    return sqrt(n+1)/(2**n*factorial(n+1))
def dot(u,v):
    return sum(x*y for x,y in zip(u,v,strict=True))
def star(x):
    return [2*mp.sqrt(n+1)*mp.besselj(n+1,x)/x
            if x else mp.mpf(n==0) for n in range(N+2)]
def guess(r,exact):
    rho=r*mp.pi
    norm=c(4,mp.sqrt)*rho**4
    a=star(2*mp.pi)
    def step(*arg,details=False):
        lam=arg[0]
        if exact:
            ts=[mp.mpf(1)]
            w=[mp.mpf(1)]
        else:
            _,T,w0,w1=arg
            ts=[0,T,1]
            w=[w0,w1,1-w0-w1]
        d=len(ts)
        x=[rho*mp.sqrt(t) for t in ts]
        S=[[v/norm for v in star(t)] for t in x]
        if not exact:
            deriv=[(n*S[1][n] - x[1]*mp.sqrt(mp.mpf(n+1)/(n+2))*S[1][n+1])/(2*T)
                   for n in range(N+1)]
        dual=[]
        primal=[]
        P=mp.mpf(0)
        G=[mp.mpf(0) for _ in range(d)]
        D=mp.mpf(0)
        for m in range(N+1):
            mult=2 if m else 1
            I=block(m,exact)
            b=mp.matrix([a[n] for n in I])
            U=mp.matrix([[v[n] for v in S] for n in I])
            if m<M:
                C=U.T*U
                R=mp.diag([1/wi for wi in w])
                f=U.T*b
                h=lam*dot(b,b)
                for _ in range(35):
                    z=mp.lu_solve(C+h*R,f)
                    v=b-U*z
                    new=lam*dot(v,v)/(1-lam*dot(z,R*z))
                    if abs(new/h-1)<mp.mpf('1e-42'):
                        break
                    h=new
                else:
                    raise RuntimeError("no convergence")
                dual.append(list(z))
                v=v/mp.norm(v)
                primal.append(list(v))
                P+=mult*dot(v,b)**2
                for i,y in enumerate(U.T*v):
                    G[i]+=mult*y*y
                if not exact:
                    D+=2*mult*dot(U[:,1],v)*dot(v,[deriv[n] for n in I])
            else:
                P+=mult*dot(b,b)
                for i in range(d):
                    G[i]+=mult*dot(U[:,i],U[:,i])
                if not exact:
                    D+=2*mult*dot(U[:,1],[deriv[n] for n in I])
        if details:
            return lam,ts,w,dual,primal
        z0=P-mp.mpf('.5000000000000005')
        if exact:
            return z0
        return z0, G[0]-G[1], G[2]-G[1], D
    init=[3.2] if exact else [1/10.89634708,0.4768556012,0.1737859080,0.5510215924]
    sol=mp.findroot(step,init,tol=mp.mpf('1e-19'),maxsteps=20,verify=True)
    return step(*([sol] if exact else list(sol)),details=True)

def split(b):
    """Bernstein enclosures on the two halves, via de Casteljau."""
    lo,hi=[],[]
    while b:
        lo.append(b[0])
        hi.append(b[-1])
        b=[(a+c)/2 for a,c in zip(b,b[1:])]
    return lo,hi[::-1]
def verify_sup(poly,cap):
    d=len(poly)-1
    b=[sum(poly[k]*comb(j,k)/comb(d,k) for k in range(j+1)) for j in range(d+1)]
    todo=[(b,0)]
    leaves=0
    while todo:
        p,depth=todo.pop()
        if all(y<cap for y in p):
            leaves+=1
        else:
            assert depth<55, (depth,max(float(t) for t in p),cap.str(15))
            todo.extend((h,depth+1) for h in split(p))
    return leaves

def enc(x):
    return arb(mp.nstr(x,51))

def certify(radius,exact):
    # Everything the solver supplied is treated as an arbitrary witness.
    lam,ts,w,dual,primal=guess(mp.mpf(radius),exact)
    lam=enc(lam)
    if exact:
        ts,w=[arb(1)],[arb(1)]
    else:
        ts=[arb(0),enc(ts[1]),arb(1)]
        u,v=enc(w[0]),enc(w[1])
        w=[u,v,1-u-v]
        assert 0<ts[1] and ts[1]<1
    assert all(y>0 for y in w) and lam>0
    q=2*arb.pi()
    rho=arb.pi()*arb(radius)
    assert 0<rho and rho<1 and q<7 and N>=24
    norm=c(4,lambda y:arb(y).sqrt())*rho**4
    def coef(n):
        return c(n,lambda y:arb(y).sqrt())
    def amp(n,s,zero=False):
        if zero:
            return arb(int(n==0))
        return 2*arb(n+1).sqrt()*s.bessel_j(n+1)/s
    a=[amp(n,q) for n in range(N+1)]
    S=[[amp(n,rho*t.sqrt(),zero=t==0)/norm for n in range(N+1)] for t in ts]
    # All unexamined angular blocks are charged at their full planet power.
    rest=1-sum((n+1)*v**2 for n,v in enumerate(a))
    assert rest>0
    upper_trace=lam*rest
    for m,z0 in enumerate(dual):
        I=block(m,exact)
        mult=2 if m else 1
        z=list(map(enc,z0))
        slack=1-lam*sum(b*b/p for b,p in zip(z,w,strict=True))
        assert slack>0
        loss=sum((a[n]-sum(b*s[n] for b,s in zip(z,S,strict=True)))**2 for n in I)
        tail=coef(N+1)*(q**(N+1)+rho**(N+1)*sum(abs(b) for b in z)/norm)
        upper_trace+=mult*lam*(loss+2*tail**2)/slack
    assert len(dual)==len(primal)==M
    for m in range(M,N+1):
        upper_trace+=2*lam*sum(a[n]**2 for n in block(m,exact))
    low=lam/2-upper_trace
    assert low>0
    # Each finite measurement is a projection onto a real vector in its block.
    # A[n] is amplitude as polynomial in t after factoring out sqrt(t) if odd.
    # e[n] bounds the error uniformly by the first omitted term.
    L=N//2+K
    A,e=[],[]
    for n in range(N+1):
        b=[arb(0)]*(L+1)
        term=coef(n)*rho**n/norm
        for j in range(K+1):
            b[n//2+j]=term
            term*=-rho**2/(4*(j+1)*(n+j+2))
        A.append(b)
        e.append(abs(term))
    P=arb(0)
    poly=[arb(0)]*(2*L+2)
    err=arb(0)
    for m in range(N+1):
        I=block(m,exact)
        mult=2 if m else 1
        if m<M:
            vs=[list(map(enc,primal[m]))]
        else:
            vs=[[arb(int(i==j)) for j in I] for i in I]
        for v in vs:
            length2=dot(v,v)
            assert length2>0
            fac=mult/length2
            P+=fac*dot(v,[a[n] for n in I])**2
            b=[dot(v,[A[n][j] for n in I]) for j in range(L+1)]
            delta=dot([abs(y) for y in v],[e[n] for n in I])
            err+=fac*delta*(2*sum(abs(y) for y in b)+delta)
            for j,y in enumerate(b):
                if y==0: continue
                for k,z in enumerate(b):
                    poly[j+k+(m%2)]+=fac*y*z
    assert P>arb(1)/2 and P<arb('.500000000000001')
    cap=low.upper()+arb('1.0e-13')
    leaves=verify_sup(poly,cap-err)
    return low,cap,norm**2,leaves
def rounded(x,k,up):
    value=(x.upper() if up else x.lower())*10**k
    return int((value.ceil() if up else value.floor()).unique_fmpz())
def band(lo,hi,k):
    def show(b):
        return f'{b//10**k}.{b%10**k:0{k}d}'
    assert lo<hi
    return f'[{show(rounded(lo,k,False))}, {show(rounded(hi,k,True))}]'
if __name__=='__main__':
    if not __debug__: raise RuntimeError('normal Python required')
    print('Radius in lambda/D. Power divided by 5*(pi*radius)^8/1920^2.')
    print('Outward-rounded bounds, continuum of star positions, throughput >= 0.5.')
    for f in ['.001','.01','.03','.06']:
        L,U,s,n=certify(f,False)
        X,Y,_,m=certify(f,True)
        print(f,'adapted',band(L,U,11),'exact-rejection',band(X,Y,11),
              'ratio',band(X/U,Y/L,7),'Bernstein boxes',n,m,
              'adapted absolute',band(s*L,s*U,30),flush=True)
