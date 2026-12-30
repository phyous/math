"""Rational minimax enclosure and direct monochromatic pupil checks."""
from fractions import Fraction as F
from math import factorial, isqrt, pi, sqrt, cos, sin

N=10**16
T=F("0.4768556012")
weights=[F("0.1737859080"),F("0.5510215924"),F("0.2751924996")]
levels=[F("0.0829482"),F("0.02829201"),F("0.000121984")]
mult=[1,2,2]
kappa=F("10.89634708")
half=F(1,2)

def boundsqrt(x):
    a=isqrt((x*N*N).numerator//(x*N*N).denominator)
    return F(a,N),F(a+1,N)

def pi_box():
    def atan(d):
        return sum(F((-1)**i,d**(2*i+1)*(2*i+1)) for i in range(25))
    q=16*atan(5)-4*atan(239)
    error=F(16,51*5**51)+F(4,51*239**51)
    x=F('3.141592653589793238462643383279')
    e=F(1,10**30)
    assert x<q-error<q+error<x+e
    return x,x+e

def bessel_box(n,lo,hi):
    # J_{n+1}(2*pi) as a series in pi with positive/negative terms separated.
    # The last retained term is positive. Subsequent magnitudes decrease.
    k=n+1
    lower=upper=F(0)
    for j in range(27):
        d=factorial(j)*factorial(j+k)
        l=lo**(2*j+k)/d
        h=hi**(2*j+k)/d
        if j%2:
            lower-=h
            upper-=l
        else:
            lower+=l
            upper+=h
    lower-=hi**(54+k)/(factorial(27)*factorial(27+k))
    assert upper<0 or lower>0
    a=(n+1)*min(abs(lower),abs(upper))**2/hi**2
    b=(n+1)*max(abs(lower),abs(upper))**2/lo**2
    return (F(a.numerator*N//a.denominator,N),
            F(b.numerator*N//b.denominator+1,N))

def coefficients():
    lo,hi=pi_box()
    sq={n:bessel_box(n,lo,hi) for n in [*range(5),*range(6,25,2)]}
    a=sq[4]
    tail=[1-sum((j+1)*sq[j][1-i] for j in range(5)) for i in range(2)]
    b=[sum(sq[j][i] for j in range(6,25,2)) for i in range(2)]
    # Bound all n >= 26, both parities. From the first Bessel term the
    # squared-coefficient majorants have consecutive ratio pi²/((n+1)(n+2)).
    b[1]+=2*27*hi**52/factorial(27)**2
    return a,b,tail

def radial():
    # Weighted projection of t^2 away from 1,t in m=0 and from t in |m|=2.
    assert sum(weights)==1
    p,q,r=weights
    _,x,y,z,w=[p*int(j==0)+q*T**j+r for j in range(5)]
    A=(x*y-z)/(y-x*x)
    B=-y-A*x
    C=-z/y
    assert A*y+B*x+z==0 and C*y+z==0
    polys=[[B,A,F(1)],[F(0),C,F(1)],[F(0),F(0),F(1)]]
    vals=[]
    for c in polys:
        vals.append(sum(v*(c[0]+t*c[1]+t*t)**2 for v,t in
                        zip(weights,[F(0),T,F(1)])))
    return polys,vals

def certificate():
    a,b,tail=coefficients()
    polys,lamb=radial()
    def gain(u,upper):
        i=int(upper)
        return (a[i]-b[1-i])*u+2*boundsqrt(a[i]*b[i]*u*(1-u))[i]
    # Dual lower bound on the minimax value.
    def sup(lam):
        d=a[1]-b[0]-kappa*lam
        return (d+boundsqrt(d*d+4*a[1]*b[1])[1])/2
    low=(half-tail[1]-sum(c*sup(l) for c,l in zip(mult,lamb)))/kappa
    # Constructive upper bound. All u are below the throughput saturation point.
    assert max(levels)*(a[1]+b[1])<a[0]
    tau=tail[0]+sum(c*gain(u,False) for c,u in zip(mult,levels))
    assert tau>half
    h=[F(0)]*5
    for l,u,pol in zip(mult,levels,polys):
        for i,p in enumerate(pol):
            for j,q in enumerate(pol):
                h[i+j]+=l*u*p*q
    # Subtract h4*t*(t-1)*(t-T)^2 <= 0. The remaining tiny coefficients
    # can be bounded separately on 0 <= t <= 1.
    rem=[v-h[4]*p for v,p in zip(h,[0,-T*T,T*T+2*T,-2*T-1,1])]
    high=sum(max(F(0),v) for v in rem)
    assert F(".00263179")<low<=high<F(".00263182")
    # Concavity gives the exact hard-null optimum at a common head power.
    h0,h1=F(".090169"),F(".090172")
    assert tail[1]+5*gain(h0/5,True)<half<tail[0]+5*gain(h1/5,False)
    assert h0/high>F('34.26') and h1/low<F('34.27')
    print(f"adapted bounds {float(low):.11f} to {float(high):.11f},"
          f" hard-null coefficient between {float(h0)} and {float(h1)}")
    print(f"ratio bracket {float(h0/high):.6f} to {float(h1/low):.6f}"
          " (printed limits rounded)")
    return [[float(x) for x in p] for p in polys]

def basis(n,s):
    if s==0:return float(n==0)
    term=(s/2)**(n+1)/factorial(n+1)
    total=term
    for j in range(1,48):
        term*=-(s/2)**2/(j*(n+1+j))
        total+=term
    return 2*sqrt(n+1)*total/s

def cn(n):
    return sqrt(n+1)/(2**n*factorial(n+1))

def finite(rho,polys,hard=False):
    # One normalized coherent mode per active angular frequency. All other
    # angular frequencies pass their radial orders >=5. Truncate at n=24.
    nmax=24
    p=[basis(n,2*pi) for n in range(nmax+1)]
    norm=sqrt(sum(p[n]**2 for n in range(6,nmax+1,2)))
    def leakage(s):
        return [basis(n,s) for n in range(nmax+1)]
    def response(c):
        # Free tail power, excluding the five even m in {0,+/-2,+/-4}.
        return sum((n+1-(5 if n%2==0 else 0))*c[n]**2 for n in range(5,nmax+1))
    def mode(j,u):
        v=[0.]*(nmax+1)
        v[4]=sqrt(u)
        for n in range(6,nmax+1,2):
            v[n]=sqrt(1-u)*p[n]/norm
        if not hard:
            for n in range(2*j,4,2):
                v[n]=v[4]*polys[j][n//2]*rho**(4-n)*cn(4)/cn(n)
        a=sqrt(sum(x*x for x in v))
        return [x/a for x in v]
    def project(c,modes):
        return response(c)+sum(l*sum(x*y for x,y in zip(v,c))**2
                               for l,v in zip(mult,modes))
    def calibrated(scale):
        return [mode(j,scale*(1 if hard else float(levels[j]))) for j in range(3)]
    lo,hi=(0,.1) if hard else (.98,1.02)
    assert project(p,calibrated(lo))<.5<project(p,calibrated(hi))
    for _ in range(55):
        mid=(lo+hi)/2
        if project(p,calibrated(mid))<.5:lo=mid
        else:hi=mid
    modes=calibrated(hi)
    assert abs(project(p,modes)-.5)<1.e-12
    worst=max(project(leakage(rho*i/300),modes) for i in range(301))
    outside=project(leakage(1.2*rho),modes)
    return worst/(cn(4)*rho**4)**2,outside/worst

def pupil_check():
    # Direct two-dimensional pupil integral for complex Zernike modes.
    # Radial Gauss integration replaced by midpoint sampling with Richardson.
    def quad(n,m,steps):
        total=0.
        for j in range(steps):
            r=(j+.5)/steps
            rad=0.
            for k in range((n-m)//2+1):
                rad+=(-1)**k*factorial(n-k)*r**(n-2*k)/(
                    factorial(k)*factorial((n+m)//2-k)*factorial((n-m)//2-k))
            for i in range(64):
                t=2*pi*i/64
                total+=r*rad*cos(2*pi*r*cos(t)-m*t-n*pi/2)
        return 2*sqrt(n+1)*total/(steps*64)
    err=0.
    for n in range(7):
        for m in range(n%2,n+1,2):
            direct=(4*quad(n,m,600)-quad(n,m,300))/3
            err=max(err,abs(direct-basis(n,2*pi)))
    assert err<1.e-7
    print("direct pupil quadrature max amplitude error",err)

if __name__=="__main__":
    polys=certificate()
    pupil_check()
    for r in (.0001,.001,.01,.03,.06):
        f,out=finite(r*pi,polys)
        h,hout=finite(r*pi,polys,True)
        same_edge=h*hout/(f*out)
        assert 3.9 < same_edge < 5
        print(f"radius {r} lambda/D: normalized {f:.7f}, hard/adapted {h/f:.3f},"
              f" 20% oversize edge/design {out:.2f}, hard/adapted at same edge {same_edge:.3f}")
        assert out>2 and h>f
        if r<=.001:assert abs(f-.0026318)<.000001
