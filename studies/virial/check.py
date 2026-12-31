"""Rational certificates and independent operator calculations. Python 3.10+."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import factorial, prod, comb


@lru_cache(None)
def basis(d, n):
    if d == 1:
        return ((n,),)
    return tuple((i,) + j for i in range(n + 1) for j in basis(d - 1, n - i))


def add(*indices):
    return tuple(map(sum, zip(*indices)))


def mul(f, g):
    p = Counter()
    for a, v in f.items():
        for b, w in g.items():
            p[add(a, b)] += v*w
    return {a: c for a, c in p.items() if c}


def power(f, n):
    out = {(0,)*len(next(iter(f))): 1}
    for _ in range(n):
        out = mul(out, f)
    return out


def linear(terms):
    p = Counter()
    for c, f in terms:
        for a, v in f.items():
            p[a] += c*v
    return {a: c for a, c in p.items() if c}


def deriv(f, i):
    return {a[:i]+(a[i]-1,)+a[i+1:]: v*a[i] for a, v in f.items() if a[i]}


def evaluate(f, pt):
    return sum(v*prod(x**i for x, i in zip(pt, a)) for a, v in f.items())


def unit(d, i):
    return tuple(int(i == j) for j in range(d))


def dot(row, col):
    assert len(row) == len(col)
    return sum(a*b for a, b in zip(row, col) if a and b)


def axes(d):
    return [{unit(d, i): 1} for i in range(d)]


def rob(fs):
    a, b, c = [mul(f, f) for f in fs]
    u = linear([(1, a), (-1, b)])
    v = linear([(1, a), (1, b), (-1, c)])
    w = mul(linear([(1, a), (-1, c)]), linear([(1, b), (-1, c)]))
    return linear([(1, mul(mul(u, u), v)), (1, mul(c, w))])


def det(a):
    """Fraction-free elimination on an integer matrix."""
    a = [r.copy() for r in a]
    sign, u = 1, 1
    n = len(a)
    for j in range(n-1):
        k = next((i for i in range(j, n) if a[i][j]), None)
        if k is None:
            return 0
        if j != k:
            a[j], a[k] = a[k], a[j]
            sign *= -1
        v = a[j][j]
        for i in range(j+1, n):
            for l in range(j+1, n):
                a[i][l], rem = divmod(v*a[i][l]-a[i][j]*a[j][l], u)
                assert rem == 0
        u = v
    return sign*a[-1][-1]


def ldl(g):
    """Return strict LDL factors or fail."""
    p, a = [], []
    for i, r in enumerate(g):
        assert len(r) == len(g)
        v = [Q(x) for x in r[:i+1]]
        for j in range(i):
            assert g[j][i] == r[j]
            if v[j]:
                v[j] /= p[j]
                for k in range(j+1, i+1):
                    v[k] -= v[j]*p[j]*(a[k][j] if k < i else v[j])
        assert v[i] > 0, (i, float(v[i]))
        p.append(v[i])
        a.append(v[:i]+[Q(1)])
    return a, p


def solve(factors, b):
    a, p = factors
    y = []
    for i in range(len(p)):
        y.append(b[i]-dot(a[i][:i], y))
    z = [v/d for v, d in zip(y, p)]
    for i in reversed(range(len(z))):
        for j in range(i):
            z[j] -= a[i][j]*z[i]
    return z


def grad(f, m):
    d = 3
    polys = [mul({v: 1}, deriv(f, i)) for v in basis(d, m) for i in range(d)]
    cols = basis(d, sum(next(iter(f)))+m-1)
    return [[g.get(a, 0) for a in cols] for g in polys]


def basic():
    f = rob(axes(3))
    s = [v for v in product((-1, 0, 1), repeat=3)
         if v > tuple(-i for i in v) and evaluate(f, v) == 0]
    assert len(s) == 10
    a = [[evaluate({e: 1}, v) for e in basis(3, 3)] for v in s]
    b = [[r[j] for j in range(32) if j not in (7, 8)] for r in grad(f, 3)]
    assert det(a) == 128
    assert det(b) == 2**38 * 3**9 * 11 * 31**2
    print("Robinson determinants", det(a), det(b))
    return s


def integer_example(nodes):
    m = [[11, -10, -15], [0, 16, -20], [0, -4, 16]]
    n = [[4, 5, 10], [0, 4, 5], [0, 1, 4]]
    assert [[dot(r, c) for c in zip(*n)] for r in m] == [
        [44*int(i == j) for j in range(3)] for i in range(3)]
    q2 = [power(v, 2) for v in axes(3)]
    u0 = rob([linear(zip(r, q2)) for r in m])
    radius = linear((1, v) for v in q2)
    u = linear([(1, u0), (1, power(radius, 6))])
    pts = []
    for v in nodes:
        z = [dot(r, v) for r in n]
        a = tuple(Q(x, sum(z)) for x in z)
        assert min(a) > 0
        assert evaluate(rob([linear(zip(r, axes(3))) for r in m]), a) == 0
        pts.append(a)
    for k in (6, 7):
        rows = grad(u, 2*k-11)
        gram = [[dot(r, s) for s in rows] for r in rows]
        factors = ldl(gram)
        v = [0 if any(i % 2 for i in e) else
             sum(prod(x**(j//2) for x, j in zip(a, e)) for a in pts)
             for e in basis(3, 2*k)]
        lam = solve(factors, [dot(r, v) for r in rows])
        proj = [a-dot(lam, c) for a, c in zip(v, zip(*rows))]
        assert all(dot(r, proj) == 0 for r in rows)
        nu = dict(zip(basis(3, 2*k), proj))
        g = [[nu[add(a, b)]-Q(int(a == b), 10**9) for a in basis(3, k)]
             for b in basis(3, k)]
        _, piv = ldl(g)
        print("k", k, "full row rank", len(gram), "strict LDL pivots", len(piv),
              "after subtracting 10^-9 I, smallest %.9g" % float(min(piv)))
    return u



def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


@lru_cache(None)
def contractions(b, c):
    return [(e, prod(comb(i, k)*comb(j, k)*factorial(k)
                     for i, j, k in zip(b, c, e)))
            for e in product(*(range(min(i, j)+1) for i, j in zip(b, c)))]


def pbw_engine(moment):
    """Real and imaginary parts from p^b q^c by normal ordering."""
    @lru_cache(None)
    def normal(a, b):
        v = [Q(0)]*4
        for e, k in contractions(a, b):
            j = sum(e)
            v[j % 4] += Q(k, 2**j)*moment(sub(a, e), sub(b, e))
        return (v[0]-v[2], v[1]-v[3])

    def value(a, b, c, d, phase=0, skip_leading=False):
        v = [Q(0)]*4
        for e, k in contractions(b, c):
            j = sum(e)
            if skip_leading and not j:
                continue
            r, s = normal(sub(add(a, c), e), sub(add(b, d), e))
            v[(phase-j) % 4] += k*r
            v[(phase-j+1) % 4] += k*s
        return (v[0]-v[2], v[1]-v[3])

    return value


def check_rows(v, d, E, potential, shift):
    empty = (0,)*d
    h = [(u, empty, c) for u, c in potential.items()]+[
        (empty, add(unit(d, i), unit(d, i)), Q(1, 2)) for i in range(d)]
    s_count = e_count = 0
    for k in range(2*shift+3):
        for exp in basis(2*d, k):
            a, b = exp[:d], exp[d:]
            sums = [Q(0), Q(0)]
            for u, w, c in h:
                xy = v(a, b, u, w, skip_leading=True)
                yx = v(u, w, a, b, skip_leading=True)
                for j in (0, 1):
                    sums[j] += c*(xy[j]-yx[j])
            assert not any(sums), (a, b, sums)
            s_count += 1
            if k <= 2*shift:
                sums = [-E*r for r in v(a, b, empty, empty)]
                for u, w, c in h:
                    for j, r in enumerate(v(a, b, u, w)):
                        sums[j] += c*r
                assert not any(sums), (a, b, sums)
                e_count += 1
    return s_count, e_count


def gaussian(a, var):
    if any(k % 2 for k in a):
        return 0
    return var**(sum(a)//2)*prod(prod(range(1, k, 2)) for k in a)


def quartic(t, E=0):
    d = 5
    q2 = [power(v, 2) for v in axes(d)]
    radius = linear((1, v) for v in q2)
    potential = linear([(Q(32, 31), power(radius, 2)), (-3, radius)]+[
        (-4, mul(q2[i], q2[(i+1) % d])) for i in range(d)])
    def moment(a, b):
        assert sum(a)+sum(b) <= 4
        if any(k % 2 for k in a):
            return 0
        if sum(a) == 4:
            if 4 in a:
                return 13*t*t+Q(31*t, 16)+Q(31*E, 480)
            i, j = [l for l in range(d) if a[l]]
            return t*t*(8 if j-i in (1, 4) else 1)
        return (t if sum(a) else 1)*gaussian(b, 2*t+Q(4*E, 15))

    v = pbw_engine(moment)
    rows = check_rows(v, d, E, potential, 0)
    indices = [(w[:d], w[d:]) for k in range(3) for w in basis(2*d, k)]
    def entry(a, b, c, e):
        r, i = v((0,)*d, b, add(a, c), e, sum(e)-sum(b))
        assert not i
        return r

    _, piv = ldl([[entry(a, b, c, e) for c, e in indices] for a, b in indices])
    print("Quartic", t, E, "rows", rows, "LDL order", len(piv),
          "min pivot %.8g" % float(min(piv)), "kinetic", 5*t+Q(2*E, 3))


def fit(u, m):
    a = grad(u, m)
    g = [[dot(r, s) for s in a] for r in a]
    factors = ldl(g)
    def match(rhs):
        z = solve(factors, rhs)
        out = [dot(r, z) for r in zip(*a)]
        assert [dot(r, out) for r in a] == rhs
        return dict(zip(basis(3, 11+m), out))
    return match


def level_seven_rows(u, t, E):
    """Check all constraints in PBW order. No PSD claim for this algebra test."""
    d, n, a = 3, 12, Q(7, 10)
    axes_d = range(d)
    q2 = [power(v, 2) for v in axes(d)]
    radius = linear((1, v) for v in q2)
    potential = linear([(1, u), (-a, radius)])
    s = t+Q(2*n, d*(n+2))*E
    b = ((d*Q(n+2, 2*n)+Q(2, n))*s*t-E*t-Q(1, 4))/(a*Q(n-2, n))
    def ix(*I):
        return tuple(I.count(j) for j in axes_d)

    def digits(m):
        return tuple(j for j, k in enumerate(m) for _ in range(k))

    def low(ex, ey=()):
        if sum(ex) == 4:
            q = gaussian(ex, 1)*b/(d+2)
        else:
            q = gaussian(ex, t)
        return q*gaussian(ey, s)

    def M(I, J=()):
        return low(ix(*I), ix(*J))

    def diff(I, J, f):
        for i in J:
            f = deriv(f, i)
        return sum(c*low(add(ix(*I), ex)) for ex, c in f.items())

    def A(i, j):
        return M((), (i, j))+2*a*M((i, j))

    def B(i, j, k, l):
        return (2*a*M((i, j, k, l))+M((j, k), (i, l))
                +M((i, k), (j, l))+M((i, j), (k, l)))

    def rhs(i, j, k, l):
        return (M((), (i, j, k, l))+2*a*(
            M((i, l), (j, k))+M((j, l), (i, k))+M((k, l), (i, j)))
            +Q(1, 4)*diff((l,), (i, j, k), u))

    def target(i, j):
        return n*(E*M((), (i, j))+Q(1, 4)*diff((), (i, j), potential)
                  +sum(a*M((l, l), (i, j))-Q(1, 2)*M((), (i, j, l, l))
                       for l in axes_d))

    delta = lambda i, j: int(i == j)
    D = {(i, j): (target(i, j)-sum(rhs(i, j, l, l)/3 for l in axes_d))/(d-1)
         for i, j in product(axes_d, repeat=2)}

    def C(i, j, l, k):
        return (rhs(i, j, k, l)/3 + delta(l, k)*D[i, j]
                -(delta(l, i)*D[j, k]+delta(l, j)*D[i, k])/2)

    for i, j, k, l in product(axes_d, repeat=4):
        assert C(i, j, l, k)+C(i, k, l, j)+C(j, k, l, i) == rhs(i, j, k, l)
    for i, j in product(axes_d, repeat=2):
        assert sum(C(i, j, l, l) for l in axes_d) == target(i, j)
    f1, f3 = fit(u, 1), fit(u, 3)
    x12 = f1([A(*digits(e), j) for e in basis(d, 1) for j in axes_d])
    x14 = f3([B(*digits(e), j) for e in basis(d, 3) for j in axes_d])
    mix = {p: f1([C(*digits(p), *digits(e), j)
                  for e in basis(d, 1) for j in axes_d]) for p in basis(d, 2)}

    def moment(x, y):
        assert sum(x)+sum(y) <= 14
        if sum(x) == 14:
            return x14[x]
        if sum(x) == 12:
            if sum(y) == 2:
                return mix[y][x]
            if sum(y) == 0:
                return x12[x]
        return low(x, y)
    rows = check_rows(pbw_engine(moment), d, E, potential, 1)
    assert rows == (210, 28)
    print("Degree twelve PBW rows", rows, "t", t, "E", E)




def radial_kernel(D):
    """Rank of (O,P) -> grad_p O + q P, in dimension three."""
    pivots = {}
    count = 0
    prime = 1009
    for k in (D, D-2):
        for u in basis(6, k):
            if sum(u[3:]) % 2 != int(k == D):
                continue
            count += 1
            if k == D:
                col = {(i, sub(u, unit(6, i+3))): u[i+3]
                       for i in range(3) if u[i+3]}
            else:
                col = {(i, add(u, unit(6, i))): 1 for i in range(3)}
            while col:
                key = min(col)
                if key not in pivots:
                    inv = pow(col[key], -1, prime)
                    pivots[key] = {e: (v*inv) % prime for e, v in col.items()}
                    break
                w = col[key]
                for e, v in pivots[key].items():
                    col[e] = (col.get(e, 0)-w*v) % prime
                    if not col[e]:
                        del col[e]
    nullity = count-len(pivots)
    assert nullity == sum(len(basis(3, D-2*j)) for j in range(1, D//2+1, 2))
    return nullity


def weyl(H, F, imaginary):
    """Left multiplication by a separated H in symmetric order."""
    result = Counter()
    for v, c in H.items():
        a, b = v[:3], v[3:]
        assert not any(a) or not any(b)
        sign = 1 if any(a) else -1
        for w, d in F.items():
            for e, coef in contractions(a, w[3:]) if any(a) else contractions(b, w[:3]):
                k = sum(e)
                if k % 2 != int(imaginary):
                    continue
                coeff = c*d*coef*(-1)**(k//2)*sign**k*Q(1+int(imaginary), 2**k)
                result[sub(add(v, w), e+e)] += coeff
    return {v: c for v, c in result.items() if c}


def higher_rows(ell):
    n = 6*ell
    c = Q(n+2, 2)
    a = c/(n-2)
    ax = axes(6)
    R = linear((1, power(v, 2)) for v in ax[:3])
    T = linear((1, power(v, 2)) for v in ax[3:])
    z = linear((1, mul(x, y)) for x, y in zip(ax[:3], ax[3:]))
    base = [(Q(1, 2), T), (-a, R), (-13, power(R, 0))]
    seen = 0
    for j in range(1, ell+1, 2):
        h = (j-1)//2
        for m in range(ell-j+1):
            k = 2*(m+j)
            # Gamma radii with common unit scale and the required angular moments.
            shape = 10*n**2
            gamma = lambda r: prod(shape+i for i in range(r))
            angle = lambda r: c**r*prod(Q(2*i+1, 2*(shape+i)) for i in range(r))
            diff = gamma(m+h)*gamma(h+1)-gamma(m+h+1)*gamma(h)
            assert (2*m*gamma(m+h)*gamma(h+1)*angle(h+1)
                    +j*c*diff*angle(h)) == 0
            for f in (power(R, m), power(ax[0], 2*m)):
                O = mul(f, power(z, j))
                P = mul(f, power(z, j-1))
                flow = linear((1, mul(ax[3+i], deriv(f, i))) for i in range(3))
                goal = linear([(-1, mul(flow, power(z, j))),
                               (-j*c, mul(T, P)), (j*c, mul(R, P))])
                reduced = []
                for i in (0, 1):
                    U = power(ax[i], n)
                    H = linear(base+[(1, U)])
                    res = linear([(1, weyl(H, O, True)), (-n*j, weyl(H, P, False))])
                    # Eliminate high terms by exact triangular polynomial division.
                    while max(map(sum, res)) >= n:
                        top = max(map(sum, res))
                        assert top <= n+k-6
                        factor = {}
                        for e, val in res.items():
                            if sum(e) == top:
                                assert e[i] >= n
                                factor[sub(e, next(iter(U)))] = val
                        res = linear([(1, res), (-1, weyl(H, factor, False))])
                    assert {e: v for e, v in res.items() if sum(e) == k} == goal
                    assert max(map(sum, res)) == k
                    reduced.append(res)
                assert reduced[0] == reduced[1]
                seen += 1
    print("m", ell, "kernel dimension at highest degree", radial_kernel(2*ell),
          "independent Weyl reductions", seen)



def low_certificate(q, p, M):
    """Degree-four compatibility, then the PBW Gram near the excluded endpoint."""
    d, n, c = 3, 12, 7
    E = Q(d*c, n)*(p-q)
    assert q*p >= Q(1, 4)
    if q*p == Q(1, 4):
        value = -2*d*p*q-c*(d*d*p*q-d*(d+2)*q**2)+n*E*d*q+Q(n*d, 4)
        assert value == d*(Q(n-2, 4)+2*c*q**2) > 0
        return
    X = ((d*c+2)*M - n*E*q-Q(n, 4))/(c*(d+2))

    def moment(a, b):
        j = sum(a)+sum(b)
        assert j <= 4
        if j < 4:
            return gaussian(a, q)*gaussian(b, p)
        return gaussian(a, 1)*gaussian(b, 1)*(X if not any(b) else M)

    assert d*c*(p-q) == n*E
    for i, j in product(range(d), repeat=2):
        v, w = unit(d, i), unit(d, j)
        z = (0,)*d
        res = n*E*moment(add(v, w), z)+Q(n*int(i == j), 4)
        for k in range(d):
            h = unit(d, k)
            res -= moment(add(v, h), add(w, h))+moment(add(w, h), add(v, h))
            res -= c*(moment(add(v, w), add(h, h))-moment(add(v, w, h, h), z))
        assert res == 0

    value = pbw_engine(moment)
    indices = [(e[:d], e[d:]) for k in range(3) for e in basis(2*d, k)]

    def entry(a, b, u, v):
        r, im = value((0,)*d, b, add(a, u), v, sum(v)-sum(b))
        assert not im
        return r

    _, piv = ldl([[entry(a, b, u, v) for a, b in indices] for u, v in indices])
    print("Accepted low kinetic", d*p/2, "E", E, "minimum pivot %.8g" % float(min(piv)))


if __name__ == "__main__":
    for lam in (Q(1), Q(2), Q(1, 5)):
        low_certificate(1/(2*lam), lam/2, 0)
        for step in (Q(1, 10**7), Q(1), Q(3), Q(10)):
            low_certificate(1/(2*lam)+step, lam/2+step, Q(10**5))
    for m in range(2, 7):
        higher_rows(m)
    f = integer_example(basic())
    level_seven_rows(f, 11, Q(-7, 3))
    level_seven_rows(f, 3, Q(0))
    for v in (1, 3, 10, 30, 100, 300):
        quartic(v)
    quartic(101, -11)
    quartic(101, 7)
