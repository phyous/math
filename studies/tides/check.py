"""Exact certificate for the upper Radau barrier and direct forward controls.
Unknowns in the polynomial part are w (radius ratio) and u (inner density ratio).
"""
from fractions import Fraction as F
from math import comb,prod,sqrt,ceil,log,exp
from random import Random


class Poly:
    def __init__(self,a):
        if type(a) is Poly:
            self.p=a.p
        elif type(a) is dict:
            self.p={ij:v for ij,v in a.items() if v}
        else:
            self.p={(0,0):a} if a else {}

    def __eq__(self,b):
        return self.p==Poly(b).p

    def __add__(self,b):
        c=self.p.copy()
        for ij,v in Poly(b).p.items():
            c[ij]=c.get(ij,0)+v
        return Poly(c)

    __radd__=__add__

    def __neg__(self):
        return Poly({ij:-v for ij,v in self.p.items()})

    def __sub__(self,b):
        return self+(-Poly(b))

    def __rsub__(self,b):
        return b+(-self)

    def __mul__(self,b):
        c={}
        for (i,j),v in self.p.items():
            for (k,l),h in Poly(b).p.items():
                key=i+k,j+l
                c[key]=c.get(key,0)+v*h
        return Poly(c)

    __rmul__=__mul__

    def __pow__(self,n):
        assert n>=0
        return prod([self]*n,start=Poly(1))

    def dw(self):
        return Poly({(i-1,j):i*v for (i,j),v in self.p.items() if i})

    def du(self):
        return Poly({(i,j-1):j*v for (i,j),v in self.p.items() if j})

    def subs(self,w,u):
        return sum(v*w**i*u**j for (i,j),v in self.p.items())

    def coeff(self):
        n=max(j for _,j in self.p)
        return [Poly({(i,0):v for (i,j),v in self.p.items() if j==k}) for k in range(n,-1,-1)]


def det(M):
    if len(M)==1:
        return M[0][0]
    return sum((-1)**j*v*det([r[:j]+r[j+1:] for r in M[1:]])
               for j,v in enumerate(M[0]) if v!=0)


def resultant(U,V):
    a,b=U.coeff(),V.coeff()
    r,s=len(a)-1,len(b)-1
    M=[[0]*j+a+[0]*(s-1-j) for j in range(s)]
    M+=[[0]*j+b+[0]*(r-1-j) for j in range(r)]
    return det(M)


def sign(p,sgn,label):
    # Coefficients of (1+t)^d p(t/(1+t)).
    assert p.p and all(j==0 for i,j in p.p)
    d=max(i for i,j in p.p)
    b=[sum(v*comb(d-i,k-i) for (i,j),v in p.p.items() if i<=k) for k in range(d+1)]
    assert all(sgn*x>=0 for x in b) and any(b)
    print(label,"degree",d,"nonzero coefficients",sum(x!=0 for x in b),"sign",sgn)


w=Poly({(1,0):1})
u=Poly({(0,1):1})
a=F(35,39)
h=F(7,9)
D=u+(1-u)*w**3
N=39*u+(35-39*u)*w**5
E=7+9*u+(8-9*u)*w**5
T=5*D*(7+9*u)-3*u*E
R=Poly({(i,j):v for j,row in enumerate([
    [-147,-441,-882,-690,135,557,576,192],
    [402,1206,1712,1140,-510,-1322,-1296,-432],
    [-243,-729,-783,-405,405,783,729,243]]) for i,v in enumerate(row)})


def dp(num,den):
    return num.du()*den-num*den.du(),num.dw()*den-num*den.dw()


def certify():
    Qu,Qw=dp(N,D)
    Fu,Fw=dp(u,D)
    Zu,Zw=dp(T,D*E)
    assert Qu==w**3*(1-w)*(4*w**4+4*w**3+4*w**2+39*w+39)
    assert Qu*Fw-Qw*Fu==10*w**7*(9*u-7)*D
    # Chain rule dZ = -156D/E² dQ + (1-w)^3 R/(5 E²) dF
    for q,f,z in ((Qu,Fu,Zu),(Qw,Fw,Zw)):
        assert z==-20*D*q+(1-w)**3*R*f
    assert R.subs(1,u)==100*(9*u-7)
    assert R.du().subs(1,h)==900 and R.dw().subs(1,h)==-F(350,3)
    sign(R.subs(w,0),-1,"R(0)")
    sign(R.subs(w,h),1,"R(7/9)")
    sign(R.du().subs(w,0),1,"Ru(0)")
    sign(R.du().subs(w,h),1,"Ru(7/9)")
    P=Qw*R.du()-Qu*R.dw()
    A=40*N*D**2-T*(5*D*E-T)
    sign(resultant(R,P),-1,"Res(R,P)")
    sign(resultant(R,A),-1,"Res(R,A)")


def expansion():
    # Treat w as delta and u as a bounded analytic remainder in this function.
    t=w
    arg=(1-t,h-F(7,54)*t+u*t**2)
    do,no,eo,to,ro=(p.subs(*arg) for p in (D,N,E,T,R))
    assert min(i for i,j in ro.p)>=2
    assert min(i for i,j in (no-(35+F(35,3)*t**2)*do).p)>=3
    ratio2=256*no**5*to**2
    den2=196*35**5*do**5*(5*do*eo-to)**2
    assert min(i for i,j in (ratio2-(1-F(7,162)*t**5)*den2).p)>=6
    print("critical expansion verified through fifth order")


def shell(w,u):
    d=u+(1-u)*w**3
    q=(u+(float(a)-u)*w**5)/d
    z=(7+9*u)/(7+9*u+(8-9*u)*w**5)-.6*u/d
    return q,z


def stationary(w):
    c,b,d=[sum(v*w**i for (i,j),v in R.p.items() if j==k) for k in range(3)]
    u=-2*c/(b+sqrt(b*b-4*c*d))
    return u,*shell(w,u)


def atmoment(q):
    l,r=0.,1.
    for _ in range(55):
        w=(l+r)/2
        if stationary(w)[1]>q:
            l=w
        else:
            r=w
    return w,stationary(w)[2]


def radau(w,u,e):
    # Integrate the classical Radau variable independently on the core and mantle.
    def layer(inner,outer,ratio,y):
        n=ceil(1100*log(outer/inner))
        dx=log(outer/inner)/n
        def H(s,y):
            return 6-y*(y-1)-6*ratio(s)*(y+1)
        for i in range(n):
            t=i*dx
            k1=H(t,y)
            k2=H(t+dx/2,y+dx*k1/2)
            k3=H(t+dx/2,y+dx*k2/2)
            k4=H(t+dx,y+dx*k3)
            y+=dx*(k1+2*k2+2*k3+k4)/6
        return y
    y=layer(e/2,e,lambda t:101/(101+128*exp(-3*t)),0.)
    y=layer(e,1.,lambda t:7/9,y)
    y=layer(1.,1/w,lambda t:u/(u+(1-u)*exp(-3*t)),y)
    return (2+y)/5


def controls():
    print("radius    density u    moment q       Love infimum    rigidity")
    for w in (.25,.5,.75,.95):
        u,q,z=stationary(w)
        assert abs(atmoment(q)[0]-w)<1e-10
        print(w,*[f"{v:.11f}" for v in (u,q,(1-z)/z,1.5*q**2.5*z/(1-z))])
        for e in (.8,.2,.05):
            d=21/130616*e**(13/3)
            zi=(7/15-.4*d)/(1+d)
            vi=zi+.6*u
            regular=vi/(vi+(1-vi)*w**5)-.6*u/(u+(1-u)*w**3)
            assert regular<z and abs(radau(w,u,e)-regular)<8e-13
        for shift in (-.001,.001):
            # Retune u to the old moment at a perturbed radius.
            w2=w+shift
            u2=(q*w2**3-float(a)*w2**5)/(1-w2**5-q*(1-w2**3))
            assert 0<u2<float(h)
            q2,z2=shell(w2,u2)
            assert abs(q2-q)<1e-13 and z2<z
    rng=Random(314)
    count=0
    for _ in range(500):
        # Positive monotone layered controls. Propagate v through jumps.
        n=rng.randint(2,14)
        rho=sorted([rng.randint(10,29) for _ in range(n)],reverse=True)
        m=j=0
        v=1.
        for i,p in enumerate(rho,1):
            m+=p*(i**3-(i-1)**3)
            j+=p*(i**5-(i-1)**5)
            v=v/(v+(1-v)*((i-1)/i)**5)
            nxt=rho[i] if i<n else 0
            v-=.6*(p-nxt)*i**3/m
        q=j/(m*n**2)
        if float(a)<q<1:
            count+=1
            assert 1-.6*q<v<atmoment(q)[1]
    print("layer controls in the upper branch",count,"of 500")
    assert count>150


if __name__=="__main__":
    certify()
    expansion()
    controls()
