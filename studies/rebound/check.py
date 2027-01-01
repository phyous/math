"""Local algebra, Weyl signs, and independent orbit checks. Standard Python 3.10+."""
import itertools
import math
from fractions import Fraction as F


class Poly(dict):
    """Sparse polynomial, tuple exponents. No external symbolic package."""
    def __init__(self, n, terms=()):
        super().__init__()
        self.n = n
        for ix, v in terms:
            assert len(ix) == n and min(ix) >= 0
            self[ix] = self.get(ix, 0) + v
            if not self[ix]:
                del self[ix]

    def coerce(self, rhs):
        if isinstance(rhs, Poly):
            assert self.n == rhs.n
            return rhs
        return Poly(self.n, [((0,) * self.n, rhs)])

    def __add__(self, rhs):
        b = self.coerce(rhs)
        return Poly(self.n, itertools.chain(self.items(), b.items()))

    __radd__ = __add__

    def __neg__(self):
        return Poly(self.n, ((i, -x) for i, x in self.items()))

    def __sub__(self, rhs):
        return self + -rhs

    def __rsub__(self, lhs):
        return lhs + -self

    def __mul__(self, rhs):
        b = self.coerce(rhs)
        return Poly(self.n,
            ((tuple(x+y for x, y in zip(i, j)), s*t)
             for i, s in self.items() for j, t in b.items()))

    __rmul__ = __mul__

    def __pow__(self, n):
        assert n >= 0
        y = self.coerce(1)
        for _ in range(n):
            y = y * self
        return y

    def diff(self, j, n=1):
        return Poly(self.n,
            ((ix[:j] + (ix[j]-n,) + ix[j+1:],
              v * (math.factorial(ix[j]) // math.factorial(ix[j]-n)))
             for ix, v in self.items() if ix[j] >= n))

    def lap(self):
        return sum(self.diff(i, 2) for i in range(self.n))


def variables(n):
    return [Poly(n, [(tuple(int(i == j) for i in range(n)), 1)]) for j in range(n)]


def verify_map(Q, z, k, vertical=None):
    w = sum(x*x for x in z) ** (k-1)
    assert sum(x*x for x in Q) == sum(x*x for x in z)**k
    assert all(not x.lap() for x in Q)
    for i, x in enumerate(Q):
        if vertical:
            assert not sum(x.diff(l)*u for l, u in enumerate(vertical))
        for j, y in enumerate(Q):
            assert sum(x.diff(l)*y.diff(l) for l in range(len(z))) == int(i == j)*k*k*w
    tested = 0
    for idx in itertools.product(range(5), repeat=len(Q)):
        if sum(idx) > 4:
            continue
        f = math.prod(x**i for x, i in zip(Q, idx))
        rhs = 0*w
        for j, p in enumerate(idx):
            if p >= 2:
                rhs += p*(p-1)*math.prod(x**(i-2*int(j == l))
                                          for l, (x, i) in enumerate(zip(Q, idx)))
        assert f.lap() == k*k*w*rhs
        tested += 1
    return tested


def lift_checks():
    a, b = variables(2)
    u, v = a, b
    n = 0
    for k in range(2, 9):
        u, v = a*u-b*v, a*v+b*u
        n += verify_map([u, v], [a, b], k)
    a, b, c, d = variables(4)
    n += verify_map([2*(a*c+b*d), 2*(b*c-a*d), a*a+b*b-c*c-d*d],
                    [a, b, c, d], 2, [-b, a, -d, c])
    assert n == 140
    print(n, "exact polynomial Laplacian tests plus map, metric and circle identities")


# Formal coordinate order (x, p, t), t = -i h. Canonical differential operators
# provide an independent check on the alternating-derivative Weyl expansion.
X, P, T = variables(3)


def action(a, f):
    assert all(i[1] == 0 for i in f)
    out = X*0
    for (i, j, k), value in a.items():
        for m in range(i+1):
            out += (F(value, 2**i)*math.comb(i, m)*X**m*T**(j+k)
                    * (X**(i-m)*f).diff(0, j))
    return out


def expansion(a, b, parity):
    out = 0*X
    for j in range(parity, 1+max(sum(i[:2]) for i in a), 2):
        for l in range(j+1):
            c = F((-1)**l, 2**j * math.factorial(l) * math.factorial(j-l))
            out += (T**j*c*a.diff(1, j-l).diff(0, l)
                    * b.diff(0, j-l).diff(1, l))
    return out


def weyl_checks():
    tests = 0
    for h in (P**2*F(1, 2)+X**4, X**4*P**2-2+X**3*P,
              X**6+X**2*P**2+2*P):
        for a in (X**2*P**3+3, P**6-X*P, X**2*P**2+X**4*P):
            even = expansion(h, a, 0)
            odd = expansion(h, a, 1)
            assert all(k % 2 == 0 for i, j, k in even)
            assert all(k % 2 == 1 for i, j, k in odd)
            for m in (0, 1, 3, 6, 8, 11):
                f = X**m
                ab = action(h, action(a, f))
                ba = action(a, action(h, f))
                assert action(even, f)*2 == ab+ba
                assert action(odd, f)*2 == ab-ba
                tests += 2
    assert tests == 108
    print(tests, "exact operator products including both commutator signs")


def time_checks():
    # Fourier transform of a(tau) = exp(-tau^2/2) in the convention of section 5.
    # Off-diagonal energy entries must evaluate a at the negative mean energy.
    # Translate a by a nonzero center to distinguish signs.
    import cmath
    count = 0
    for c in (-1.25, 0.5):
        for left, right in itertools.product((-3, -1, 2, 4), repeat=2):
            n, dv = 600, 0.02
            s = sum(cmath.exp(-v*v/2+1j*c*v)*cmath.exp(0.5j*left*v)
                    * cmath.exp(0.5j*right*v)
                    for v in (i*dv for i in range(-n, n+1)))
            val = s*dv/math.sqrt(2*math.pi)
            ref = math.exp(-0.5*(c + (left+right)/2)**2)
            assert abs(val-ref) < 5e-14
            count += 1
    print(count, "ordinary-time Fourier comparisons")


def orbit(beta, eta):
    # R = 1, kappa = 1/2, angular momentum L = eta > 0. Integrate
    # the Binet ODE for u = r_star/r from the turn, using angle as time.
    # Scale its derivative by u**(-beta/2), using the radial energy identity
    # v^2 + u^(2-beta) = 1 to keep the outward leg well conditioned.
    # No advance angle formula is used to locate the return.
    rstar = eta**(2/(2-beta))

    def rhs(state):
        u, v, time = state
        return v*u**(beta/2), (beta/2-1)*u**(1-beta/2), (rstar/u)**2/eta

    def step(y, dt):
        def plus(d, r):
            return tuple(a+r*b for a, b in zip(y, d))
        k1 = rhs(y)
        k2 = rhs(plus(k1, dt/2))
        k3 = rhs(plus(k2, dt/2))
        k4 = rhs(plus(k3, dt))
        return plus(tuple(a+2*b+2*c+d for a, b, c, d in zip(k1, k2, k3, k4)), dt/6)

    ang, y = 0.0, (1.0, 0.0, 0.0)
    for _ in range(40000):
        u, v, _ = y
        dt = 0.0015 * min(1, u**(1-beta/2)/max(1e-12, abs(v)))
        z = step(y, dt)
        if z[0] <= rstar:
            lo, hi = 0., dt
            for _ in range(45):
                mid = (lo+hi)/2
                if step(y, mid)[0] > rstar:
                    lo = mid
                else:
                    hi = mid
            y = step(y, hi)
            ang += hi
            break
        ang, y = ang+dt, z
    else:
        raise AssertionError("no return")
    assert abs(y[0]-rstar) < 5e-14
    assert abs(y[1]**2+y[0]**(2-beta)-1) < 1e-10
    return ang, y[2]


def orbit_checks():
    print("beta    L        distance/R     relative time error")
    for b in (F(2, 3), F(1), F(6, 5), F(4, 3)):
        beta = float(b)
        lam = 2/(2-beta)
        for eta in (0.1, 0.01, 0.001):
            ang, time = orbit(beta, eta)
            distance = 2*abs(math.sin(2*ang))
            terr = time*(1+beta/2)-1
            print(f"{str(b):>4} {eta:7.3f} {distance:17.10f} {terr:18.10f}")
            assert abs(ang-lam*math.acos(eta)) < 3e-7
            assert abs(distance-2*abs(math.sin(math.pi*lam))) < 13*eta
            assert abs(terr) < 7*eta**1.8


if __name__ == "__main__":
    lift_checks()
    weyl_checks()
    time_checks()
    orbit_checks()
