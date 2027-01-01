"""Planar ICA checks. Python 3.11+ standard library. No external files."""
import cmath
from decimal import Decimal, localcontext
from fractions import Fraction as Q
from math import cos, exp, fsum, hypot, isqrt, log, pi, prod, sin, sqrt
from random import Random


def rootbounds(x):
    m = 10**12
    k = isqrt(x.numerator*m*m // x.denominator)
    assert Q(k,m)**2 <= x < Q(k+1,m)**2
    return Q(k,m),Q(k+1,m)


def cbounds(x):
    u,v = rootbounds(1+x*x)
    return rootbounds((v+1)/(2*v*v))[0],rootbounds((u+1)/(2*u*u))[1]


def arithmetic():
    # Certify all the small rational roundings in the stationarity argument.
    j = Q(612,1000)
    assert j*j < Q(3,8)
    def clower(r):
        return min(cbounds(r)[0],rootbounds(1/(1+r))[0])
    x = Q(13,10)
    _,R = rootbounds(1+x*x)
    assert 8*R**5-R**4-16*R**3-11*R**2+4*R+4 < 0
    assert cbounds(x)[1] < Q(701,1000)
    assert 2/j < Q(327,100)
    for i,k in [(327,220),(220,190),(190,185)]:
        assert (Q(1701,1000)-clower(Q(i,100)))/j < Q(k,100)
    assert clower(Q(185,100)) > Q(592,1000)
    for lo,hi,cmax,lmin in [(13,15,701,457),(15,20,657,431),(20,37,569,320)]:
        c0,l0 = Q(cmax,1000),Q(lmin,1000)
        assert cbounds(Q(lo,10))[1] < c0
        assert min(2*(1-cbounds(Q(i,10))[1])/Q(i,10) for i in (lo,hi)) > l0
        b = 1+c0-Q(592,1000)
        v = min(1/(j+l0),b/(2*l0))
        assert 2*v*(b-v*l0) < Q(lo,10)
    x = Q(408,1000)
    assert 2*(1-cbounds(x)[1])/x > Q(27,100)
    assert 1/(j+Q(27,100))**2 < Q(4,3)
    print("Rational stationarity bounds verified.")


def complex_test():
    rng = Random(1817)
    count = 0
    for a in (1,4):
        h = sqrt(a/24)
        for q in (2,3,4,5,7,10,12):
            pairs = [(1,0),(0,1j),(2,2j),(2,-2j),(1+1j,0),(0,0)]
            for _ in range(16):
                pairs.append(tuple(complex(rng.uniform(-2,2),rng.uniform(-2,2))
                                   for _ in range(2)))
            for x,y in pairs:
                def raw(theta):
                    return prod(1+(h*(x*cos(t)+y*sin(t))**2)**2 for t in
                                (theta+pi*k/q for k in range(q)))
                D = x*x+y*y
                A = raw(0)
                B = raw(pi/(2*q))
                terms = []
                for e in (-1,1):
                    p = cmath.sqrt(1+1j*e*h*D)
                    for f in (-1,1):
                        for g in (-1,1):
                            term = 1j*e*h*(x+1j*g*y)**2*(1+f*p)**2/16
                            terms.append(term**q)
                error = abs(A-B+2*sum(terms))
                assert error < 1e-11*max(1,abs(A),abs(B),*map(abs,terms))
                count += 1
    print(count,"complex product checks passed.")


def F(w):
    return 4*cmath.log((1+cmath.sqrt(1+w))/2)


def F1(w):
    u = cmath.sqrt(1+w)
    return 2/(u*(1+u))


def F2(w):
    u = cmath.sqrt(1+w)
    return -(1+2*u)/(u**3*(1+u)**2)


def det(M):
    return sum(M[0][i]*(M[1][i-2]*M[2][i-1]-M[1][i-1]*M[2][i-2])
               for i in range(3))


def solve(M,f):
    return [det([[f[i] if k==j else M[i][k] for k in range(3)]
                 for i in range(3)])/det(M) for j in range(3)]


def derivatives(h,p):
    n,d,t = p
    j = 1/(4*h)
    w = t+1j*d
    r2 = d*d+t*t
    x = n+r2/n-2*d
    dx = [1-r2/n**2,2*(d/n-1),2*t/n]
    l = -F1(1j*x).imag
    lp = -F2(1j*x).real
    A = j+l
    grad = [2/n-A*dx[0],-A*dx[1]-2*j-F1(w).imag,-A*dx[2]+F1(w).real]
    Qx = [[r2/n**2,-d/n,-t/n],[-d/n,1,0],[-t/n,0,1]]
    R,I = F2(w).real,F2(w).imag
    J = [[2/n**2,0,0],[0,R,I],[0,I,-R]]
    for i in range(3):
        for k in range(3):
            J[i][k] += 2*A/n*Qx[i][k]+lp*dx[i]*dx[k]
    gamma = (n+r2/n)*j-2*log(n/4)-F(w).real+F(1j*x).real
    dk = (.5+2*h*l)*(.5+2*h*l+4*h*x*lp)
    return gamma,dk,grad,J


def saddle(a):
    H = sqrt(a/24)
    p = [8,0,0]
    for k in range(1,21):
        h = k*H/20
        p = [v*h for v in p]
        for _ in range(7):
            g,D,f,J = derivatives(h,p)
            p = [v+w for v,w in zip(p,solve(J,f))]
        n,d,t = p
        g,D,f,J = derivatives(h,p)
        assert max(map(abs,f)) < 1e-8
        assert n > hypot(d,t) and d>0 and t>0 and g>0
        assert J[0][0]>0 and J[0][0]*J[1][1]>J[0][1]**2 and det(J)>0
        p = [v/h for v in p]
    C = 2*sqrt(2*pi)*D/(h*h*n*sqrt(det(J)))
    return g,C,(n,d,t)


def radial(q,a):
    # Exact integer recurrence for the characteristic polynomial.
    U,W = [0]*(q+1),[0]*(q+1)
    U[0],W[0],W[1] = 2,1,2
    for j in range(2,q+1):
        Z = W[:]
        for k in range(1,j+1):
            Z[k] += 2*W[k-1]-(U[k-2] if k>1 else 0)
        U,W = W,Z
    raw = [[0]*(2*q+1) for _ in range(3)]
    for m in range(0,2*q+1,2):
        raw[0][m] = sum((-1)**((m//2-j)%2)*W[j]*W[m-j] for j in
                        range(max(0,m-q),min(m,q)+1))
        if m>=q:
            raw[1][m] = -2*(-1)**(m//2)*W[m-q]
    raw[0][2*q] += 2
    raw[2][2*q] = 1
    a = Q(a)
    den = (96*q*q*a.denominator)**q
    coefs = []
    for k,Z in enumerate(raw):
        B = [0]*(2*q+1)
        for m in range(0,2*q+1,2):
            v = Z[m]*(96*q*q*a.denominator)**(q-m//2)*a.numerator**(m//2)*2**m
            for j in range(m,k*q-1,-1):
                B[j] += v
                v = -v*(j*j-(k*q)**2)//(m-j+1)
        coefs.append([Decimal(z)/den for z in reversed(B)])
    return coefs


def direct(q,a,step,angles,precision):
    # Integrate with u=||X||²/2 as radial coordinate.
    with localcontext() as ctx:
        ctx.prec = precision
        A,B,C = radial(q,a)
        def horner(poly,x):
            y = poly[0]
            for b in poly[1:]:
                y = y*x+b
            return y
        nodes = [(cos(pi*(j+.5)/(2*angles))**2,cos(pi*(j+.5)/angles))
                 for j in range(angles)]
        du = Decimal(1)/step
        e = (-du).exp()
        w = (-du/2).exp()*du
        u = du/2
        H2 = []
        for _ in range((14*q+32)*step):
            base = horner(A,u)
            assert base > 0
            b = float(2*horner(B,u)/base)
            c = float(2*C[0]*u**(2*q)/base)
            assert 0<=c<=1.000000001
            def angle(v,t):
                common = 1+c*t
                err = b*b*v
                assert common**2-err > -1e-12
                return 2*err/(common+sqrt(max(0,common**2-err)))
            H2.append(float(base*w)*fsum(angle(v,t) for v,t in nodes)/angles)
            u += du
            w *= e
        return fsum(H2)


def source(g,C,p,a):
    # Re-evaluate the original three-parameter formula and the undifferentiated objective.
    h = sqrt(a/24)
    def original(P):
        n,d,t = P
        vtilde = cmath.sqrt((d+1j*t)/h)
        v,xi = abs(vtilde),cmath.phase(vtilde)
        theta = .5*log(n/h/v**2)
        y1 = cmath.exp(1j*pi/4)/(sqrt(h)*vtilde)
        def root(y):
            d = cmath.sqrt(y*y-1)
            return min((y+d,y-d),key=abs)
        w1,w2 = root(y1),root(1j*y1)
        assert abs(w2)<abs(w1)<1 and 0<xi<pi/4 and theta>0
        amp = (-(vtilde**2).real/4-2*log(abs(1+w1**2))
               -2*log(abs(1+w2**2))+2*log(abs(w1)))
        B2 = v*v*(sin(xi)**2+cmath.sinh(theta).real**2)
        avg = fsum(log(1+h*h*16*B2**2*cos(pi*j/180)**4) for j in range(180))/180
        return -4*theta+B2+avg-2*amp
    assert abs(original(p)-g)<1e-11
    # A centered finite-difference Hessian in the same coordinates.
    J = derivatives(h,p)[3]
    eps = min(0.0002,p[1]/20,p[2]/20)
    for i in range(3):
        for k in range(3):
            def shift(e,f):
                return original([p[j]+eps*(e*(i==j)+f*(k==j)) for j in range(3)])
            val = (shift(1,1)+shift(-1,-1)-shift(1,-1)-shift(-1,1))/(4*eps**2)
            assert abs(val-J[i][k]) < 1e-5*(1+abs(J[i][k]))
    if a==4:
        assert abs(g-2.3688473413)<1e-9 and abs(C-24.1875300346)<1e-8
    if a==1:
        assert abs(g-3.9112768387)<1e-9 and abs(C-17.9567209639)<1e-8


def onset():
    # Direct elementary symmetric sums over each set of q mixing directions.
    def cosd(x):
        c,v = Decimal(1),Decimal(1)
        for i in range(1,85):
            v = -v*x*x/((2*i)*(2*i-1))
            c += v
        return c
    def polynomial(q,h):
        out = [Decimal(1)]+[Decimal(0)]*q
        for i in range(q):
            t = 16*cosd(P*(2*i+h)/(2*q))**4
            for j in range(q,0,-1):
                out[j] += t*out[j-1]
        return out
    with localcontext() as ctx:
        ctx.prec = 88
        P = Decimal("3.1415926535897932384626433832795028841971693993751058209749445923078164062862089986280348253421")
        for q in range(2,33):
            p = polynomial(q,0)
            r = polynomial(q,1)
            k = (q+1)//2
            assert max(abs(p[j]-r[j]) for j in range(k)) < Decimal("1e-42")
            assert abs(abs(p[k]-r[k])-(8 if q%2==0 else 16*q)) < Decimal("1e-42")
    print("First distinguishing Hermite coefficient passed for q=2 to 32.")


def perturbed(q,a,b):
    with localcontext() as ctx:
        ctx.prec = 96
        A,B,_ = radial(q,a)
        D,E,_ = radial(q,b)
        def horner(poly,x):
            y = poly[0]
            for b in poly[1:]:
                y = y*x+b
            return y
        du = Decimal(1)/4
        u = du/2
        w = (-u).exp()
        e = (-du).exp()
        err,ref = Decimal(0),Decimal(0)
        for _ in range(4*(14*q+32)):
            p = horner(A,u)
            U = horner(B,u)/p
            V = horner(E,u)/horner(D,u)
            err += w*p*(V-U)**2
            ref += w*p*U**2
            u += du
            w *= e
        return float((err/ref).sqrt())


def adaptive():
    ratios = []
    for q in (2,3,8,13,18):
        for a in (Q(4),Q(1),Q(1,1000),Q(1,10**8)):
            b = a*Q(99999,100000)
            ratios.append(perturbed(q,a,b))
            assert 0<ratios[-1]<10*q*1e-5
    assert perturbed(18,Q(1,1000),Q(1,2000))>.95
    print(len(ratios),"perturbed weights, maximum relative error",max(ratios))


if __name__ == "__main__":
    arithmetic()
    complex_test()
    onset()
    adaptive()
    for a in (.001,.1,.5,1,2,3,4):
        g,C,p = saddle(a)
        print(f"a={a:5g}  Gamma={g:.10f}  C={C:.10f}  saddle={p}")
        if a>=.1:
            source(g,C,p,a)
        if a not in (1,4):
            continue
        errs=[]
        for q in (10,21,56,100):
            pred = C*sqrt(q)*exp(-q*g)
            value = direct(q,a,3,24,2*q+72)
            coarser = direct(q,a,2,16,2*q+48)
            assert abs(coarser/value-1)<1e-9
            if a==4 and q in (10,56):
                tab2 = {10:4.145185221625136e-9,56:4.443402971679872e-56}
                assert abs(value/tab2[q]-1)<1e-11
            errs.append(abs(value/pred-1))
            print(f"   q={q:3d}   H²={value:.13e}    ratio to equivalent={value/pred:.9f}")
        assert all(y<x for x,y in zip(errs,errs[1:])) and errs[0]<.06 and errs[-1]<.0021
        # Dropping the square-root factor predicts a ratio varying by sqrt(10).
        assert (1-errs[-1])/(1+errs[0])*sqrt(100/10)>2.9
