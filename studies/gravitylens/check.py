"""Exact checks of tidal acceleration probes. Python 3.10+, standard library."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import isqrt

# Fixed-point intervals [lo/S, hi/S]. All operations round outwards.
S = 10**26


def ceil_div(n, d):
    return -((-n)//d)


class Interval:
    def __init__(self, lo, hi):
        assert lo <= hi
        self.lo = lo
        self.hi = hi

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __add__(self, other):
        b = enc(other)
        return Interval(self.lo + b.lo, self.hi + b.hi)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-enc(other))

    def __rsub__(self, other):
        return enc(other) + (-self)

    def __mul__(self, other):
        b = enc(other)
        p = [x*y for x in (self.lo,self.hi) for y in (b.lo,b.hi)]
        return Interval(min(p)//S, ceil_div(max(p),S))

    __rmul__ = __mul__

    def inv(self):
        assert self.lo > 0
        return Interval(S*S//self.hi, ceil_div(S*S,self.lo))

    def __truediv__(self, other):
        return self * enc(other).inv()

    def sqrt(self):
        assert self.lo > 0
        a = isqrt(self.lo*S)
        b = isqrt(self.hi*S)
        return Interval(a,b+(b*b < self.hi*S))


def enc(x):
    if isinstance(x, Interval):
        return x
    assert type(x) in (int,Q)
    p, q = x.numerator*S, x.denominator
    return Interval(p//q, ceil_div(p,q))


def inv_matrix(a):
    n = len(a)
    t = [list(row)+[Q(i == j) for j in range(n)] for i,row in enumerate(a)]
    for i in range(n):
        k = next(k for k in range(i,n) if t[k][i])
        t[i],t[k] = t[k],t[i]
        t[i] = [x/t[i][i] for x in t[i]]
        for k in range(n):
            if k != i:
                t[k] = [x-t[k][i]*y for x,y in zip(t[k],t[i])]
    return [row[n:] for row in t]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def cmul(a,b):
    x,y = a
    u,v = b
    return x*u-y*v,x*v+y*u


def cpow(z,n):
    p = (Q(1),Q(0))
    for _ in range(n):
        p = cmul(p,z)
    return p


# Four sources. b = X^1 - i X^2 when r = 1. All w_i = 1.
nodes = [(Q(3,5),Q(0)), (Q(0),Q(-4,5)),
         (Q(-2,3),Q(1,3)), (Q(2,7),Q(3,7))]
h2 = [dot(z,z) for z in nodes]
orders = [(2,0),(2,1),(3,0),(3,1),(4,0)]
probe = [[(2*m+1)*cpow(z,m)[j]*q for z,q in zip(nodes,h2)]
         for m,j in orders]
inverse = inv_matrix(probe[:4])
speed = 1000


def gravity(r, signs):
    """Gravity part of the second readings, recomputed from pair forces."""
    masses = [a.sqrt() for a in r]
    X = [(a*z[0],-a*z[1],s*(a*(1-a*q)).sqrt())
         for a,z,s,q in zip(r,nodes,signs,h2)]
    acc = [[enc(0) for _ in range(3)] for _ in X]
    for i in range(4):
        for j in range(i):
            u = [x-y for x,y in zip(X[j],X[i])]
            d2 = dot(u,u)
            power = (d2*d2.sqrt()).inv()
            for k,y in enumerate(u):
                acc[i][k] = acc[i][k] + masses[j]*y*power
                acc[j][k] = acc[j][k] - masses[i]*y*power
    result = []
    for m,j in orders:
        val = enc(0)
        for z,x,a,q in zip(nodes,X,acc,r):
            c = (a[0]/q,-a[1]/q)
            val += m*cmul(cpow(z,m-1),c)[j]-(2*m+1)*cpow(z,m)[j]*dot(x,a)/q
        result.append(val)
    return result


def certificate():
    g = gravity([enc(1)]*4,[1]*4)
    print("Four-body competing height signs and fifth residual:")
    count = 0
    for tail in product((1,-1),repeat=3):
        if tail == (1,1,1):
            continue
        signs = (1,)+tail
        box = [Interval(999*S//1000,1001*S//1000) for _ in range(4)]
        for j in range(8):
            vals = [x-y for x,y in zip(gravity(box,signs),g)]
            after = [1+dot(row,vals[:4])/(speed*speed) for row in inverse]
            # Initial verified containment gives an exact fixed point by
            # Brouwer. Subsequent enclosures retain every such point.
            assert all(x.lo <= y.lo and y.hi <= x.hi for x,y in zip(box,after))
            box = after
        final = gravity(box,signs)[4]-g[4]
        err = final - speed**2*dot(probe[4],[a-1 for a in box])
        assert err.hi < -31*S//100 or err.lo > 31*S//100
        assert err.hi - err.lo < S//10**9
        low,high = [round(Q(x*10**5,S)) for x in (err.lo,err.hi)]
        assert low == high
        print("".join("+" if t>0 else "-" for t in signs), f"{low/10**5:+.5f}")
        count += 1
    assert count == 7


# Differentiate the physical potential in each of the seven initial-data
# variables of a body, then take the order 0,1,2 coefficients in time.
# This tests all block ranks without using the normalized-coordinate minors.
def point_gradient(m, R):
    x,z = 3*R/5,4*R/5

    def power(k, l):
        # (x-i*x*t)^k / |(x,x*t,z)|^(2*m+1+2*l)
        c = x**k/R**(2*m+1+2*l)
        f = Q(k*(k-1),2)+Q(9*(2*m+1+2*l),50)
        return [(c,0),(0,-k*c),(-f*c,0)]

    base = power(m,0)
    grad = power(m-1,0)
    high = power(m,1)
    rows = []
    for j in range(3):
        out = []
        # Inner construction uses mu, X, V.
        for part in range(2):
            def dx(i,t):
                if t < 0:
                    return 0
                p = [(1,0),(0,-1),(0,0)][i]
                first = m*cmul(p,grad[t])[part]
                h = x*high[t-1][part] if t else 0
                second = [x*high[t][part],h,z*high[t][part]][i]
                return first-(2*m+1)*second
            v = [base[j][part]] + [dx(i,j) for i in range(3)] + [dx(i,j-1) for i in range(3)]
            out.append([Q(a)*(2 if j == 2 else 1) for a in v])
        rows.append(out)
    return rows


def exact_rank(rows):
    reduced = {}
    for raw in rows:
        u = list(raw)
        for j in range(len(u)):
            if not u[j]:
                continue
            if j not in reduced:
                reduced[j] = [x/u[j] for x in u[j:]]
                break
            fac = u[j]
            for r,k in enumerate(reduced[j],j):
                u[r] -= fac*k
    return len(reduced)


def rank_test():
    for n in range(2,8):
        blocks = [[],[],[]]
        for m in range(2,2*n+2):
            body = [point_gradient(m,Q(1,i+1)) for i in range(n)]
            for j in range(3):
                for part in range(2):
                    blocks[j].append([v for g in body for v in g[j][part]])
        ranks = [exact_rank([row for j in group for row in blocks[j]])
                 for group in [(0,), (1,), (2,), (0,1), (0,2), (1,2), (0,1,2)]]
        assert ranks == [n*j for j in (3,4,4,6,7,7,7)], (n,ranks)
        print("Exact ranks at n =", n, ranks)


def wedge(a,b):
    return a[0]*b[1]-a[1]*b[0]

def dist(a,b=(0,0,0)):
    return sum((x-y)**2 for x,y in zip(a,b))

def jet(x,y,u,v):
    """Direction (u,v) changes only the two inverted heights.
    Divide both derivatives by the positive *initial* pair prefactor.
    """

    i,j,s = dist(x),dist(y),dist(x,y)
    p,d,h = 2*x[2]*u,2*y[2]*v,2*(x[2]-y[2])*(u-v)
    a = Q(3,2)*(Q(p,i)-Q(h,s))
    c = a*a+Q(3,2)*(Q(2*u*u,i)-Q(p,i)**2-Q(2*(u-v)**2,s)+Q(h,s)**2)
    V = [i*b-j*e for e,b in zip(x[:2],y[:2])]
    W = [p*b-d*e for e,b in zip(x[:2],y[:2])]
    R = [2*u*u*b-2*v*v*e for e,b in zip(x[:2],y[:2])]
    return ([a*b+e for b,e in zip(V,W)],
            [c*b+2*a*e+f for b,e,f in zip(V,W,R)])

def qform(x,y):
    """Columns of the forward derivative and the reverse quadratic.
    Reverse pair swaps the roles of the derivative coordinates.
    """
    A=jet(x,y,1,0)[0]
    B=jet(x,y,0,1)[0]
    C=jet(y,x,0,1)[0]
    D=jet(y,x,1,0)[0]
    assert wedge(A,B) and wedge(C,D)
    f=lambda u,v: wedge(jet(y,x,v,u)[1],D)/wedge(C,D)
    a,c=f(1,0),f(0,1)
    b=f(1,1)-a-c
    return A,B,[a,b,c]

def mult(a,b):
    c=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return c

def ratio(f):
    """Numerator and denominator of a binary quadratic evaluated at
    the forced ratio in the final rank-one test. Ascending powers of Y.
    """
    A,B,(a,b,c)=f
    v=[A[1],-A[0]]
    u=[-B[1],B[0]]
    d=mult(u,u)
    return [a*i+b*j+c*k for i,j,k in zip(d,mult(u,v),mult(v,v))],d

def quartic(f,g):
    a,b=ratio(f)
    c,d=ratio(g)
    return [x-y for x,y in zip(mult(a,d),mult(b,c))]

def det(M):
    M=[row.copy() for row in M]
    result=Q(1)
    for i in range(len(M)):
        k=next((k for k in range(i,len(M)) if M[k][i]),None)
        if k is None:
            return Q(0)
        if k!=i:
            M[k],M[i]=M[i],M[k]
            result=-result
        result*=M[i][i]
        for k in range(i+1,len(M)):
            t=M[k][i]/M[i][i]
            for j in range(i,len(M)):
                M[k][j]-=t*M[i][j]
    return result

def rows(f):
    return [[Q(0)]*k+f+[Q(0)]*(3-k) for k in range(4)]


def hidden_plane_test():
    test = [(1,0,1),(0,1,2),(1,1,1),(2,1,-1)]
    triples = [qform(test[0],x) for x in test[1:]]
    assert all(a[2][2] for a in triples)
    assert all(wedge(x[1],y[1]) for x,y in combinations(triples,2))
    critical = [a-b*b/(4*c) for _,_,(a,b,c) in triples]
    assert critical[:2] == [Q(193,90), Q(67,28)]
    f,g,h = triples
    p,q = quartic(f,g),quartic(f,h)
    assert [135*x for x in p] == [25200,43920,21688,-18812,-27113]
    assert [54*x for x in q] == [1996,-8732,-11705,306,243]
    d = det(rows(p)+rows(q))
    assert d == Q(-35107686261593634949446656,119574225)
    print("Quartic determinant from force derivatives",d)


if __name__ == "__main__":
    hidden_plane_test()
    rank_test()
    certificate()
