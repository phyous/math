"""Quadrature of the radiation-era induced-wave kernel in two distinct forms."""
from math import pi, sin, exp, log, atanh, fsum
from cmath import exp as cexp

# Positive half of the 8-node Gauss-Legendre rule on [-1,1].
rule=((.1834346424956498,.3626837833783620),(.525532409916329,.3137066458778873),
      (.7966664774136267,.2223810344533745),(.9602898564975363,.1012285362903763))


def grid(a,b,n):
    if a>=b:
        return
    h=(b-a)/(2*n)
    for j in range(n):
        m=a+(2*j+1)*h
        for v,w in rule:
            yield m-h*v,h*w
            yield m+h*v,h*w


def direct(p,q,k):
    u,v=p/k,q/k
    y=(u*u+v*v-3)/(2*u*v)
    assert y < -1.
    geom=(4*v*v-(1+v*v-u*u)**2)/(4*u*u*v*v)
    return 3*(y*geom*(1-.5*y*log(abs((1+y)/(1-y))))/k)**2


def H(p,q,k):
    # K=(p+q-k)^2 * H, valid on the subresonant strip.
    u,v=p/k,q/k
    r=2*u*v/(3-u*u-v*v)
    assert 0<r<1
    geom=(u+v+1)*(1-(u-v)**2)/(4*k*u*u*v*v)
    return 3*(geom*(atanh(r)/r-1)/(k*r))**2


def full_step(k,bump):
    # Separate evaluations of Omega. Split discontinuous P and moving corner.
    edges=sorted({.1,.35,.6,1.}|{k-x for x in (.1,.35,.6,1.) if .1<k-x<1.})
    rows=[]
    for a,b in zip(edges,edges[1:]):
        fp=1+bump*int(.35<a+(b-a)/2<.6)
        for p,w in grid(a,b,2):
            for c,d in zip((.1,.35,.6),(.35,.6,1.)):
                fq=1+bump*int(c==.35)
                rows.extend(w*t*fp*fq*direct(p,q,k) for q,t in grid(max(c,k-p),d,2))
    return fsum(rows)


def clipped(z):
    k=1.6-z
    return fsum(2*w*t*(p+q-k)**2*H(p,q,k)
                for p,w in grid(.6-z,.6,2) for q,t in grid(k-p,1.,2))


def bump(x,a,b):
    return exp(-.04/(x-a)-.04/(b-x)) if a<x<b else 0.


def hidden(n):
    # Compare spectra H_0(q)(1 +/- .8*bump*sin) on a compact sub-band.
    freq=(2,8,96)
    rows=[(p,w,[1.6*bump(p,.1,1.)*bump(p,.24,.55)*sin(2*pi*f*(p-.24)/.31)
                for f in freq]) for p,w in grid(.24,.55,8*n)]
    gaps=[sum(w*abs(ds[i]) for _,w,ds in rows) for i in range(3)]
    peaks=[0.]*3
    for j in range(11):
        k=1.+.05*j
        sums=[0.]*3
        for p,w,ds in rows:
            if k-p>=1.:
                continue
            fac=fsum(2*t*w*bump(q,.1,1.)*direct(p,q,k) for q,t in grid(k-p,1.,2*n))
            for i in range(3):
                sums[i]+=ds[i]*fac
        peaks=[max(a,abs(b)) for a,b in zip(peaks,sums)]
    return gaps,peaks


def optics():
    largest=0.
    for j in range(1,40):
        t=j/20
        u=v=c=0j
        analytic=0.
        for x,w in grid(max(0.,t-1.),min(1.,t),3):
            y=t-x
            X=x*(1-x)
            Y=y*(1-y)
            W=2*X*Y+(x-y)*((1-2*x)*Y-X*(1-2*y))
            prod=(1+1j*x)*(1+1j*y)
            u+=w*prod*W
            v+=w*prod.conjugate()*W
            analytic-=w*(x-y)**2*X*Y
            arg=1.5*pi*x*y
            c+=w*2j*t*cexp(1j*arg)*sin(arg)/arg
        largest=max(largest,abs(c))
        assert analytic<0 and abs(u-analytic)<1e-15 and abs(u-v)<1e-15
    assert largest>.5
    print(f"optical negative control equal on 39 slices, separating sinc gap {largest:.6f}")


def main():
    optics()
    for p,q,k in [(.58,.995,1.52),(.43,.95,1.29),(.91,.85,1.26)]:
        assert abs(direct(p,q,k)-H(p,q,k)*(p+q-k)**2)<1e-13
    for k in [1.43,1.53,1.59,1.61,1.74]:
        d=full_step(k,1)-full_step(k,0)
        v=clipped(1.6-k)
        assert abs(d-v)<2e-13
        print(f"k={k:.2f}  induced gap {d:.8g}")
    leading=H(.6,1.,1.6)/6
    for z in [.01,.001,.0001]:
        rho=clipped(z)/(z**4*leading)
        assert abs(rho-1)<6*z
        print(f"edge offset {z:g}  fourth-power ratio {rho:.8f}")
    g1,p1=hidden(16)
    g2,p2=hidden(21)
    print("input L1",*[f"{x:.6g}" for x in g2])
    print("sampled output maxima",*[f"{x:.6g}" for x in p2])
    print("coarser comparison",*[f"{x:.6g}" for x in p1])
    assert min(g2)>.05 and p2[-1]<1.e-4*p2[0]
    assert max(abs(a-b) for a,b in zip(p1,p2))<1e-9


if __name__=="__main__":
    main()
