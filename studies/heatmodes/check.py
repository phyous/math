"""Rational bounds for both global minima at Lambda=2 and direct scattering checks."""
from fractions import Fraction as F
from math import comb, log, sqrt
from random import Random


def a(n):
    return (2-F(2)**(1-2*n))/(2*n-1) if n else F(0)


def w(n, single):
    if single:
        return (3*a(n)-a(n-1))/2 - (1-F(1,4)**n)/(2*n)
    return 1/F(2*n-1) - 1/F(4*n)


def positive(poly):
    """Prove positivity on [0,1] by exact Bernstein coefficients."""
    r=len(poly)-1
    bern=[sum(poly[j]*F(comb(i,j),comb(r,j)) for j in range(i+1)) for i in range(r+1)]
    def prove(coeff,depth=0):
        if min(coeff)>0:
            return 1
        assert depth<35
        left,right=[coeff[0]],[coeff[-1]]
        while len(coeff)>1:
            coeff=[(a+b)/2 for a,b in zip(coeff,coeff[1:])]
            left.append(coeff[0])
            right.append(coeff[-1])
        return prove(left,depth+1)+prove(right[::-1],depth+1)
    return prove(bern)


def certify(single,lo,hi,z,n):
    # T=z^2. v^2 = T*b(T). Divide the target inequality by T.
    # The omitted terms of W(v)/T are positive, bounded by 2*T^n/(1-T).
    b=[F(9,4),-F(3,2),F(1,4)] if single else [F(1)]
    coeff=[w(i,single) for i in range(1,n+1)]
    assert all(0<c<2 for c in coeff[2:])
    poly=coeff+[F(0)]*len(b)
    for j,bj in enumerate(b):
        poly[j]-=lo*bj
        for i,c in enumerate(coeff):
            poly[i+j+1]-=bj*c/2
    pieces=positive(poly)
    T=z*z
    U=sum(c*T**i for i,c in enumerate(coeff))+2*T**n/(1-T)
    B=sum(c*T**i for i,c in enumerate(b))
    assert U*(1-T*B/2) < hi*B
    print('single mode' if single else 'unlimited modes', float(lo), float(hi), 'Bernstein pieces',pieces)


def kl(p,q):
    return p*log(p/q)+(1-p)*log((1-p)/(1-q))


def var(p):
    return p*(1-p)


def logit(p):
    return log((1-p)/p)


def extra(p,q,r):
    # Minimize the split penalty by the stationarity equations for t and d.
    a,b=q,p
    for _ in range(70):
        t=(a+b)/2
        d=(1-r)*p+r*t
        if r*logit(d)+(1-r)*logit(q)-logit(t)<0:
            a=t
        else:
            b=t
    return (1-r)*kl(p,d)+r*kl(t,d)+(1-r)*kl(t,q)


def env(p,q,r):
    return kl(q,p)+r*kl(p,q)+extra(p,q,r)


def runs():
    # Independent random complex unitaries from Gram-Schmidt. The unobserved
    # leads can carry more than one mode. The asymmetry is by lead.
    rng=Random(260731)
    count=0
    for n in range(3,9):
        leads=[0]+[1+(i-1)%max(2,n-3) for i in range(1,n)]
        for _ in range(80):
            rows=[]
            for i in range(n):
                y=[complex(rng.gauss(0,1),rng.gauss(0,1)) for j in range(n)]
                for row in rows:
                    s=sum(a.conjugate()*b for a,b in zip(row,y))
                    y=[b-s*a for a,b in zip(row,y)]
                d=sqrt(sum(abs(a)**2 for a in y))
                rows.append([a/d for a in y])
            T=[[abs(a)**2 for a in row] for row in rows]
            p=rng.uniform(.08,.5)
            fs=[p]+[p*rng.uniform(.02,.98) for _ in range(max(leads))]
            f=[fs[k] for k in leads]
            A=[sum(T[0][j] for j in range(n) if leads[j]==k) for k in range(1,len(fs))]
            B=[sum(T[j][0] for j in range(n) if leads[j]==k) for k in range(1,len(fs))]
            r=min(b/a for a,b in zip(A,B))
            assert 0<r<1 and abs(sum(A)-sum(B))<2e-12
            tau=sum(A)
            q=sum(a*y for a,y in zip(A,fs[1:]))/tau
            entropy=sum(T[i][j]*kl(f[j],f[i]) for i in range(n) for j in range(n))
            thermal=sum(T[0][j]*(var(p)+var(f[j])) for j in range(1,n))
            shot=sum(T[0][j]*T[0][i]*(f[j]-f[i])**2 for j in range(n) for i in range(j))
            assert abs(thermal+shot-tau*(var(p)+var(q)+(1-tau)*(p-q)**2))<2e-13
            assert entropy >= tau*env(p,q,r)-1e-12
            count+=1
    print('direct scattering comparisons',count)


def log_interval(z):
    y=(z-1)/(z+1)
    val=2*sum(y**(2*k+1)/(2*k+1) for k in range(48))
    err=2*abs(y)**97/(97*(1-y*y))
    return val-err,val+err


def five_certificate():
    a,b,c,d,e=[F(x,100) for x in [49,38,26,16,8]]
    for i in (0,1):
        def cost(x,y):
            return x*log_interval(x/y)[i]+(1-x)*log_interval((1-x)/(1-y))[i]
        s=cost(e,a)+(cost(a,e)+cost(a,b)+cost(b,c)+cost(c,d)+cost(d,e))/2
        z=s*(var(a)+var(e))/(2*(a-e)**2)
        assert F('.72606')<z<F('.72607')


def examples():
    p,q=.49,.08
    chain=[p,.38,.26,.16,q]
    # One swap and one length-five cycle.
    h=(var(p)+var(q))/(2*(p-q)**2)
    cost=kl(q,p)+.5*(kl(p,q)+sum(kl(x,y) for x,y in zip(chain,chain[1:])))
    print('five leads, two modes',h*cost)
    assert .72606<h*cost<.72607
    assert h*env(p,q,.5)>.73794239
    # One beam splitter followed by a long return. Work at a positive
    # emitted heat and decrease the distance to half occupation.
    def trial(m):
        p=.5-1/m**2
        q,d,t=.0808894,.3373459,.1746917
        route=[d+(t-d)*k/m for k in range(m+1)]
        toll=sum(kl(x,y) for x,y in zip(route,route[1:]))
        W=kl(q,p)+.5*(kl(p,q)+kl(p,d)+kl(t,d)+kl(t,q))+toll
        return (var(p)+var(q))*W/(2*(p-q)**2)
    seq=[trial(m) for m in (10,100,1000,10000)]
    print('single mode trials',seq)
    assert all(a>b for a,b in zip(seq,seq[1:])) and .73794239<seq[-1]<.73796


if __name__=='__main__':
    certify(False,F('.66048294'),F('.66048295'),F('.84039354'),80)
    certify(True,F('.73794239'),F('.73794240'),F('.65061653'),36)
    five_certificate()
    runs()
    examples()
