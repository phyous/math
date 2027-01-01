"""Exact shape identities and numerical replay of closed control histories."""
from fractions import Fraction as F
from math import atan2, asin, atan, cos, cosh, sin, sinh, sqrt, log, exp, pi, degrees


def shape(l):
    b = 1-l*l
    return l*b, b, l*l*b


def algebra():
    grid = sorted({F(p,q) for q in range(2, 36) for p in range(1,q)})
    coeffs = list(map(shape, grid))
    assert len({(a*a,e) for a,b,e in coeffs}) == len(grid)
    for l,(a,b,e) in zip(grid,coeffs):
        assert a*a == e*b and e == b-b*b
        assert a/6 - l*b/2 == -a/3
        assert (1-l**4)/24-l*a/6+l*l*b/4 == b/24+e/8
        assert (1-3*l*l) != 0 or 2*l-4*l**3 != 0
    ties = 0
    for j,y in enumerate(grid):
        ay,by,ey = coeffs[j]
        for i in range(j):
            x = grid[i]
            ax,bx,ex = coeffs[i]
            assert ay-ax == (y-x)*(1-x*x-x*y-y*y)
            assert ey-ex == y*(ay-ax)+ax*(y-x)
            if ax == ay:
                assert ex != ey
                ties += 1
    assert shape(F(3,7))[0] == shape(F(5,7))[0] == F(120,343)
    print(len(grid), 'rational shapes,', ties, 'tied pairs')


def eye(n):
    return [[float(i == j) for j in range(n)] for i in range(n)]


def transpose(M):
    return list(map(list, zip(*M)))


def plus(A,B,k=1):
    return [[x+k*y for x,y in zip(u,v)] for u,v in zip(A,B)]


def mul(*mats):
    A = mats[0]
    for B in mats[1:]:
        BT=transpose(B)
        A=[[sum(x*y for x,y in zip(u,v)) for v in BT] for u in A]
    return A


def norm(A):
    return sqrt(sum(x*x for row in A for x in row))


def power(A,n):
    assert n>=0
    out=eye(len(A))
    while n:
        if n % 2:
            out=mul(A,out)
        n//=2
        A=mul(A,A)
    return out


def inverse(A):
    (a,b),(c,d)=A
    p=a*d-b*c
    return [[d/p,-b/p],[-c/p,a/p]]


def rot(t):
    c,s=cos(t),sin(t)
    return [[c,-s],[s,c]]


def stretch(h):
    return [[exp(h),0],[0,exp(-h)]]


def turn(l,h,angle):
    # In a frame rotated by theta/2 inside R(t), the angular stage
    # has constant coefficient x*B-y*J.
    x,y=l*sinh(h)*cosh(h), .5+sinh(h)**2
    w=sqrt(y*y-x*x)
    c,s=cos(angle*w),sin(angle*w)/w
    return [[c,s*(x+y)],[s*(x-y),c]]


def excursion(l,h,angle):
    # Radius h, angle from 0, back to radius 0. The R factor is separate.
    A=rot(angle/2)
    return mul(A,stretch(-l*h),turn(l,h,angle),stretch(l*h))


def rhs(l,h,t,G):
    # Direct laboratory angular equation with no frame change.
    phase=t*(.5+sinh(h)**2)
    v=l*sinh(h)*cosh(h)
    b,c=v*cos(2*phase),v*sin(2*phase)
    return mul([[-c,b],[b,c]],G)


def direct(l,h,angle,n=200):
    G=stretch(l*h)
    dt=angle/n
    for j in range(n):
        t=dt*j
        a=rhs(l,h,t,G)
        b=rhs(l,h,t+dt/2,plus(G,a,dt/2))
        c=rhs(l,h,t+dt/2,plus(G,b,dt/2))
        d=rhs(l,h,t+dt,plus(G,c,dt))
        G=plus(G,plus(plus(a,d),plus(b,c),2),dt/6)
    A=rot(angle*(.5+sinh(h)**2))
    G=mul(A, stretch(-l*h), transpose(A), G)
    return mul(rot(-angle*sinh(h)**2),G)


def cubic(l,h):
    C=excursion(l,h,pi)
    return mul(transpose(C), C)


def quartic(l,h,t=-2/3):
    p=-4*cosh(h/2)**2*t
    assert abs(sinh(h)**2*t+sinh(h/2)**2*p)<1e-13
    Q=mul(excursion(l,h/2,p), excursion(l,h,t))
    return mul(transpose(inverse(Q)),Q)


def embed(pair,A):
    M=eye(3)
    for i in range(2):
        for j in range(2):
            M[pair[i]][pair[j]]=A[i][j]
    return M


def spatial(l,h):
    # Four arcs of a rotation commutator, then three residual turns.
    # Compute R and Y independently to check their different orders.
    Y,R=eye(3),eye(3)

    def arc(pair,t,n):
        nonlocal R,Y
        C=excursion(l,h,t/(2*sinh(h)**2*n))
        M=mul(transpose(inverse(C)), C)
        Y=mul(embed(pair,power(M,n)),Y)
        R=mul(R,embed(pair,rot(t)))

    xy,xz,yz=(0,1),(0,2),(1,2)
    for pair,t in [(xy,h),(yz,h),(xy,-h),(yz,-h)]:
        arc(pair,t,round(1/h))
    T=transpose(R)
    arc(xy,atan2(T[1][0],T[0][0]),1)
    arc(xz,asin(T[2][0]),1)
    arc(yz,atan2(T[2][1],T[2][2]),1)
    assert norm(plus(R,eye(3),-1))<1e-13
    return Y[0][2]/(h*h)


def demonstration(l,h):
    # Take a vertical incoming axis. Compare the weak separating pulse
    # with the same pulse conjugated by a common leading stretch.
    a,b,e = shape(l)
    N=round(h**-3)
    m=round(.5*log(1/h)/(h**3*(16/3)*(120/343)))
    Q=power(cubic(l,h),m)
    W=power(quartic(l,h),N)
    M=mul(Q,W,inverse(Q))
    return degrees(atan2(-W[0][1], W[1][1])), degrees(atan2(-M[0][1], M[1][1]))


def cost(h):
    def C(u,t):
        return 2*u+t*sinh(u)*cosh(u)
    N=round(h**-3)
    m=round(.5*log(1/h)/(h**3*(16/3)*(120/343)))
    return 2*N*(C(h,2/3)+C(h/2,(8/3)*cosh(h/2)**2))+4*m*C(h,pi)


if __name__ == "__main__":
    algebra()
    maxdiff=0
    for l in (0, .25, 3/7, 5/7, .9, 1):
        for h in (.1,.05,-.025):
            for t in (-2/3, 1, pi):
                X=excursion(l,h,t)
                maxdiff=max(maxdiff,norm(plus(X,direct(l,h,t),-1)))
                anti=transpose(inverse(X))
                assert norm(plus(anti,excursion(l,-h,t),-1))<1e-13
    assert maxdiff < 1e-9
    print("Laboratory RK4 vs exact propagator, max difference",maxdiff)
    for m in [10,20,40,80]:
        h=1/m
        x,y=3/7,5/7
        p,q=demonstration(x,h),demonstration(y,h)
        print("h, excursion bound, separation before and after (degrees)",
              h,exp(h)-1+pi*sinh(h)**2,q[0]-p[0],q[1]-p[1])
        assert 5.5 < q[1]-p[1] < 5.7 and 5.6*h < q[0]-p[0] < 5.9*h
        limit=degrees(atan(shape(y)[2])-atan(shape(x)[2]))
        assert abs((q[1]-p[1])-limit) < 12*h*h*(1+log(1/h))
        print("total strain", cost(h))
        for l in [x,y]:
            a,b,e=shape(l)
            assert abs(cubic(l,h)[0][0]-1-(16/3)*a*h**3)<3*h**5
            assert abs(quartic(l,h)[1][0]/h**4-e)<.1*h*h
            assert abs(spatial(l,h)-e)<.25*h*h
