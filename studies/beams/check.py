"""Outward-rounded Taylor enclosures for the angular equations.

No external solver, data files or packages. All interval comparisons use exact
integer or rational operations. The angular diagnostic is floating-point. Use Python 3.11 or newer.
"""
from fractions import Fraction as R
from math import isqrt

# Dyadic/rational endpoints of the meshes and the shooting brackets are exact.
D = 10**55 * 9 * 7 * 11 * 13 * 17


class Box:
    __slots__ = ("l", "r")

    def __init__(self, l, r):
        assert l <= r
        self.l, self.r = l, r

    def __add__(self, x):
        return Box(self.l+x.l, self.r+x.r)

    def __sub__(self, x):
        return Box(self.l-x.r, self.r-x.l)

    def __neg__(self):
        return Box(-self.r, -self.l)

    def __mul__(self, x):
        if isinstance(x, int):
            if x < 0:
                return Box(self.r*x, self.l*x)
            return Box(self.l*x, self.r*x)
        aa, ab, ba, bb = self.l*x.l, self.l*x.r, self.r*x.l, self.r*x.r
        return Box(min(aa, ab, ba, bb)//D, -(-max(aa, ab, ba, bb)//D))

    def __truediv__(self, x):
        if isinstance(x,int):
            assert x > 0
            return Box(self.l//x, -(-self.r//x))
        assert x.l > 0
        return Box((self.l*D)//(x.l if self.l<0 else x.r),
                   -((-self.r*D)//(x.r if self.r<0 else x.l)))

    def decimal(self):
        return (self.l/D, self.r/D)


def enc(x):
    a = R(x)*D
    return Box(a.numerator//a.denominator, -(-a.numerator//a.denominator))


zero, one = enc(0), enc(1)


def pole_start(eta, t, n=92):
    # |y(z)/z^2|<=1 in |z|<=1/(4 ceil(sqrt(eta))) by contraction.
    # At half this radius or smaller Cauchy gives the two tail bounds.
    d = isqrt(eta-1)+1
    assert t <= R(1,8*d)
    a = [R(0),R(0)]
    for k in range(2,n+1):
        # (2t-t^2)^2 y'' = (2t-t^2)^2 - 4 eta y^2
        rhs = {2:4,3:-4,4:1}.get(k,0)
        rhs -= 4*eta*sum((a[j]*a[k-j] for j in range(2,k-1)),R(0))
        rhs += 4*(k-1)*(k-2)*a[k-1] - (k-2)*(k-3)*a[k-2]
        a.append(rhs/(4*k*(k-1)))
    y = sum(a[j]*t**j for j in range(2,n+1))
    v = sum(j*a[j]*t**(j-1) for j in range(2,n+1))
    ey = R(4,2**n)*t*t
    ev = R(4*(n+2),2**n)*t
    return (Box(enc(y-ey).l,enc(y+ey).r), Box(enc(v-ev).l,enc(v+ev).r))


def coeffs(x, y, v, pole, eta, order):
    # y''=sign*(1-4 eta (y/p)^2), active in all test intervals.
    sign = 1 if pole else -1
    p = x*(enc(2)-x) if pole else one-x*x
    dp = (one-x)*2 if pole else x*(-2)
    assert p.l > 0
    u, q = [y,v], []
    for j in range(order-1):
        z = u[j]
        if j:
            z = z-dp*q[j-1]
        if j>1:
            z = z+q[j-2]
        q.append(z/p)
        s = zero
        for i in range((j+1)//2):
            s = s + q[i]*q[j-i]
        s = s*2
        if j%2 == 0:
            s = s + q[j//2]*q[j//2]
        v = ((one if j==0 else zero)-s*(4*eta))*sign
        u.append(v/((j+1)*(j+2)))
    return u


def step(x, y, v, h, pole, eta, order=18):
    end = x+h
    if pole:
        # Energy in section 7: y<=x²/2 and y'^2<=2y.
        Y, V = Box(0,(end*end/2).r), Box(-end.r,end.r)
    else:
        # Bootstrap |g'|<2 across the step by integrating the acceleration.
        Y, V = Box(y.l-2*h.r,y.r+2*h.r), Box(-2*D,2*D)
        M = max(abs(Y.l),abs(Y.r))
        p = D*D-end.r**2
        assert p>0 and max(abs(v.l),abs(v.r))*p**2 + h.r*(p**2+4*eta*M**2*D**2) < 2*D*p**2
        if end.r <= D//2:
            assert 100*Y.l >= 14*D
        elif end.r <= 985*D//1000:
            assert Y.l >= 0
        else:
            assert 1000*Y.l >= -3*D
    t = coeffs(x,y,v,pole,eta,order-1)
    # Normalized derivative of order n over the whole step, used in
    # Taylor's theorem for the solution and separately its derivative.
    e = coeffs(Box(x.l,end.r),Y,V,pole,eta,order)[-1]
    y1, v1 = e, e*order
    for j in range(order-1,0,-1):
        y1, v1 = y1*h+t[j], v1*h+t[j]*j
    return y1*h+t[0], v1


def endpoint(eta):
    mesh = 64*(isqrt(eta-1)+1)
    h = enc(R(1,mesh))
    assert h.l==h.r and mesh*h.l==D
    y,v = pole_start(eta,R(8,mesh))
    for j in range(8,mesh):
        y,v = step(h*j,y,v,h,True,eta)
    print("terminal derivative",eta,v.decimal())
    return v


def cap():
    # For eta=1 and c=.99 check the outside value and two shots
    # at the inner boundary, and enclose the two resulting fractions.
    b = -pole_start(1,R(1,100))[0]
    h = enc(R(1,1000))
    shots = []
    for s in ("0.30712916664","0.30712916668"):
        y, v = enc(s), zero
        for j in range(990):
            y,v = step(h*j,y,v,h,False,1)
        print("cap shot",s,y.decimal(),v.decimal())
        shots.append((y,v))
    lo,hi = shots
    assert lo[0].r < b.l and b.r < hi[0].l
    assert lo[1].r < hi[1].l
    F = enc(R(1,100))-Box(lo[1].l,hi[1].r)
    print("cap enclosure",F.decimal())
    assert F.l > enc(".64614508").r and F.r < enc(".64614509").l


def angular():
    # Exact substitution in the two iterations bounding M.
    h=R(19,45)
    M=R(109,45)
    for better in [R(16,7),R(9,4)]:
        theta=R(5,18)*(h*M)**2
        assert 0<theta<1 and h*h*theta < (1-theta)*(better-2)**2
        M=better
    y=h*M
    threshold=y+R(5,9)*y*(1+y)*(1-y/3)**2/(8*(1+y/3))
    assert threshold<R(996,1000)
    print("bound on first zero at endpoint",float(threshold))

    # A comparison outside the theorem. Keep row moments, positivity of K,
    # and the norm cap, but remove the dipole identity. Rows depend only
    # on a label in Z/39. Columns depend only on a label in {0,...,39}.
    rows=[[R(3) if j==0 or (j-1-i)%39<3 else R(-1,3) for j in range(40)]
          for i in range(39)]
    assert all(sum(row)==0 and sum(x*x for x in row)==40 for row in rows)
    mean=[sum(row[j] for row in rows)/39 for j in range(40)]
    assert mean==[3]+[R(-1,13)]*39
    assert sum(x*x for x in mean)/40==R(9,39)<R(5,18)
    assert R(10,3)**2*9/(40*39)<R(5,18)
    F=[1-2*h*x for x in mean]
    assert sum(F)==40 and F[0]<-1
    print("without dipole identity, negative adjoint entry",float(F[0]))

    # Separate floating-point test of (22) in eight screen fields.
    from math import sqrt,pi,sin,cos
    N=196
    points=[]
    for j in range(N):
        z=(2*j+1)/N-1
        r=sqrt(1-z*z)
        c,s=cos(pi*(3-sqrt(5))*j),sin(pi*(3-sqrt(5))*j)
        points.append(((r*c,r*s,z),(z*c,z*s,-r),(-s,c,0)))
    def dot(a,b):
        return sum(x*y for x,y in zip(a,b))
    grid=[]
    for i,(n,e1,e2) in enumerate(points):
        row=[]
        for j,(p,_,_) in enumerate(points):
            v=complex(dot(e1,p),dot(e2,p))
            X=dot(n,p)
            spin=0j if i==j else (1+X)*(v/abs(v))**2
            row.append((X,spin))
        grid.append(row)
    errors=[]
    low=1.
    h=float(h)
    for k in range(8):
        B=[]; a=[]
        for i,row in enumerate(grid):
            x,y,z=points[i][0]
            phase=pi*k/4+(k//2)*(x+2*y-z)
            C=complex(cos(phase),sin(phase))
            B.append([h*(X+(C*spin).real)/N for X,spin in row])
            a.append(2+.25*cos((k+1)*z))
        trans=list(zip(*B))
        F=[1.]*N
        for _ in range(36):
            G=[u*v for u,v in zip(F,a)]
            F2=[1-sum(u*v for u,v in zip(G,row)) for row in trans]
            diff=max(abs(u-v) for u,v in zip(F,F2))
            F=F2
        assert diff<1e-11
        low=min(low,min(F))
        errors.append(abs(sum(F)/N-1))
        for d in range(3):
            errors.append(abs(sum(points[i][0][d]*F[i]*(1+h*a[i]/3)
                                  for i in range(N))/N))
    print("eight adjoint tests, smallest entry",low,"largest moment error",max(errors))
    assert low>.05 and max(errors)<.01



def run():
    for a,b,s in [(10,11,1),(67,68,-1),(228,229,1)]:
        first,second = endpoint(a),endpoint(b)
        assert (first*s).l>0 and (second*s).r<0
    cap()
    angular()


if __name__=="__main__":
    run()
