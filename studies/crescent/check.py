"""Exact limiting optimum. Separate finite-degree replay by Rodrigues quadrature."""
from fractions import Fraction as F
from math import comb,factorial,pi,sin,cos,sqrt


def G(j):
    return F((-1)**(j+1)*(2*j-1)*(j-2),4**(j+1)*factorial(j)**2)


def bern(c,a,b):
    # Coefficients after x=a+(b-a)y, then ordinary monomials to Bernstein.
    n=len(c)-1
    p=[sum(c[i]*comb(i,j)*a**(i-j)*(b-a)**j for i in range(j,n+1)) for j in range(n+1)]
    return [sum(p[i]*F(comb(k,i),comb(n,i)) for i in range(k+1)) for k in range(n+1)]


def derivative(t,n):
    return sum((2*j-3)*G(j)*t**(2*j-6) for j in range(3,n+1))


def bound(lo,hi,n,upper):
    return 36*sum(G(j)*(hi if (G(j)>0)==upper else lo)**(2*j-3) for j in range(3,n+1))


def certify():
    # Alternating series upper cutoff at j=17.
    c=[(2*j-3)*G(j) for j in range(3,18)]
    assert max(bern(c,40,49)) < -F(1,10000)
    assert max(bern([(i+1)*p for i,p in enumerate(c[1:])],0,40)) < -F(4,10**6)
    lo=F(5374480904552,10**12)
    hi=F(5374480904553,10**12)
    assert derivative(lo,24)>0>derivative(hi,25)
    assert F(7678792688,10**10)<bound(lo,hi,24,False)
    assert bound(lo,hi,25,True)<F(7678792690,10**10)
    assert 36*(1+F(49,8))/343<F(3,4)
    print("unique optimum in",float(lo),float(hi), "peak in 0.7678792688 .. 0.7678792690")
    return float(lo)


def latitude(l,m):
    # ∫(1-x²) P_l^m(x) dx. An omitted π for odd m is restored at the end.
    if (l-m)%2:
        return 0.
    b=F(1,2) if m%2 else F(1)
    value=F(1) if m%2 else F(2)
    while b<2+F(m,2):
        value*=b/(b+F(1,2))
        b+=1
    terms=[]
    for p in range((l-m)//2+1):
        r=(l-m)//2-p
        coeff=F((-1)**(r+m)*factorial(2*l-2*r),
                2**l*factorial(r)*factorial(l-r)*factorial(2*p))
        terms.append(coeff*value)
        value*=(p+F(1,2))/(p+b+F(1,2))
    return sum(terms)


def latitude_weights(l):
    out=[]
    for m in range(l%2,l+1,2):
        u=latitude(l,m)
        norm=F((2*l+1)*(2 if m else 1)*factorial(l-m),4*factorial(l+m))
        w=float(norm*u*u)*(pi if m%2 else 1/pi)
        out.append((m,w))
    return out


def transform(delta,m):
    def arc(n):
        return 2*sin(n*delta/2)/n if n else delta
    return (arc(m-2)+arc(m+2))/4-cos(delta)*arc(m)/2


def finite(l):
    weights=latitude_weights(l)
    def info(t):
        d=t/l
        total=sum(w*transform(d,m)**2 for m,w in weights)
        flux=2*(sin(d)-d*cos(d))/3
        return l**4*total/((2*l+1)*flux)
    # An illustrative local numerical peak, independent of the proof at infinity.
    a,b=4.,7.
    for _ in range(45):
        c=(2*a+b)/3
        d=(a+2*b)/3
        if info(c)>info(d):
            b=d
        else:
            a=c
    t=(a+b)/2
    value=info(t)
    if l%2==0:
        assert info(pi*l)<1e-24
    assert info(pi*l/2)<value
    print(f"degree {l:3d}  l*width {t:.7f}  scaled peak {value:.7f}  scaled quadrature {info(pi*l/2):.7f}")
    return t,value


def main():
    optimum=certify()
    assert abs(2*(sin(pi)-pi*cos(pi))/3-2*pi/3)<1e-12
    for l in (8,15,32,63,128,255):
        t,p=finite(l)
        assert abs(t-optimum)<4/l and abs(p-.767879269)<2/l


if __name__=="__main__":
    main()
