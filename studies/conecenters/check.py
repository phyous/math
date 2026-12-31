"""Independent angular quadrature, finite harmonic ranks and the support cutoff."""
from cmath import exp
from fractions import Fraction as F
from math import e, pi, sqrt, cos, sin, prod, fsum


def powers(k):
    return [(i, j, k-i-j) for i in range(k+1) for j in range(k-i+1)]


def harmonic_nullity(degree, prime=1000003):
    # Specialize (1,a,-1-a) at the integer a=7. A nonzero minor mod
    # prime yields a nonzero integer-polynomial minor at transcendental e.
    terms = powers(degree-2)
    index = {v: i for i, v in enumerate(terms)}
    n = len(terms)
    mat = [[0]*n for _ in terms]
    for k, t in enumerate(terms):
        for i, a in enumerate((1, 7, -8)):
            v = list(t)
            v[i] += 2
            for j, b in enumerate(v):
                if b >= 2:
                    w = v.copy()
                    w[j] -= 2
                    mat[index[tuple(w)]][k] += a*b*(b-1)
    # Modular elimination. Every pivot must possess an inverse.
    row = 0
    for j in range(n):
        piv = next((r for r in range(row, n) if mat[r][j] % prime), None)
        if piv is None:
            continue
        mat[row], mat[piv] = mat[piv], mat[row]
        iv = pow(mat[row][j], -1, prime)
        mat[row] = [v*iv % prime for v in mat[row]]
        for r in range(row+1, n):
            if mat[r][j] % prime:
                mat[r] = [(a-b*mat[r][j]) % prime
                          for a, b in zip(mat[r], mat[row])]
        row += 1
    return n-row


def gauss(n):
    for i in range(1, n+1):
        z = cos(pi*(i-0.25)/(n+0.5))
        for _ in range(20):
            a, b = 0, 1
            for k in range(1, n+1):
                a, b = b, ((2*k-1)*z*b-(k-1)*a)/k
            der = n*(a-z*b)/(1-z*z)
            if abs(b/der) < 3e-16:
                break
            z -= b/der
        yield z, 2/((1-z*z)*der**2)


def j(l, t):
    # Use a series near zero and the forward recurrence elsewhere.
    if abs(t) < 7:
        term = t**l / prod(range(1, 2*l+2, 2))
        series = [term]
        for k in range(1, 32):
            term *= -t*t/(2*k*(2*l+2*k+1))
            series.append(term)
        return fsum(series)
    a, b = sin(t)/t, sin(t)/t**2-cos(t)/t
    for k in range(1, l+1):
        a, b = b, (2*k+1)*b/t-a
    return a


def Q(x, y, z):
    return x*x+e*y*y-(1+e)*z*z


def angular():
    # Direct spherical quadrature bypasses the Funk-Hecke formula.
    shape = []
    for z, w in gauss(28):
        for k in range(56):
            theta = k*2*pi/56
            x, y = sqrt(1-z*z)*cos(theta), sqrt(1-z*z)*sin(theta)
            shape.append((x, y, z, Q(x, y, z)*w/112))
    def measure(p, lmb, A, B):
        return sum(exp(1j*lmb*(x*p[0]+y*p[1]+z*p[2])) *
                   (-A-1j*B*x*y*z)*v for x, y, z, v in shape)
    p, q = (1, 0, 0), (1, 1, 2)
    bad = ((1, 1, 1), q, (1, 2, 1))
    controls = (p, (1, -1, 2), (1, .5, 4))
    r = sqrt(6)
    worst = 0.
    for k in (0.55, 1.1, 1.75, 2.2):
        A = (2/r**3)*k**3*j(5, k*r)
        B = -k**3*j(2, k*r)
        for point in bad:
            worst = max(worst, abs(measure(point, k, A, B)))
        for point in controls:
            val = measure(point, k, A, B)
            rr = sqrt(sum(t*t for t in point))
            ref = Q(*point)/rr**2 * (A*j(2, k*rr) +
                                      prod(point)/rr**3 * B*j(5, k*rr))
            assert abs(val-ref) < 5e-14
            assert abs(val) > 1e-10
        # The two counterexample centers kill the full two-mode space.
        a, b, c, d = (measure(v, k, i, h)
                      for v in (p, q) for i, h in ((1, 0), (0, 1)))
        assert abs(a*d-b*c) > 1e-8
    assert worst < 5e-14
    print(f"Direct angular null tests, max residual {worst:.2g}")
    print("Two-center determinant and common-radius / common-product controls pass")


def frob(t):
    return sum(F(a, t**(2*i)) for i, a in
               enumerate((2, 18, 324, 6300, 99225, 893025)))


def support():
    # u=j4(t)/t, v=j7(t)/t arise from A=j4(t)/t², B=j7(t)/t².
    # Their Fourier supports touch at the exact threshold.
    for a, b, hi in [(1, 2, 1000), (2, 6, 40), (6, F(63, 8), 2), (8, 8, 2)]:
        assert frob(a) < hi**2
        assert abs(1-F(63, b*b))/hi >= F(1, 128)
    vals = []
    quad = list(gauss(18))
    for k in range(2048):
        for z, w in quad:
            t = pi*(k+(1+z)/2)
            # Matrix cancellation is ill-conditioned at t=0.
            # For small t compute its two rows with a common denominator.
            u, v = j(4, t)/t, j(7, t)/t
            U = ((3*t**3-t**5)*u+(945-420*t**2+15*t**4)*v)/t**5
            V = (-3*t**3*u+(-945+105*t**2-t**4)*v)/t**4
            Y = t*(j(2, t)*u+j(5, t)*v)
            vals.append((w*(u*u+v*v), w*(U*U+V*V), w*Y*Y))
    base, separated, observed = (fsum(col) for col in zip(*vals))
    discrepancy = abs(2*observed/separated-1)
    assert discrepancy < 1e-9
    assert observed/base > 1/131072
    print(f"Band separation at r=R, relative quadrature discrepancy {discrepancy:.2g}")
    print(f"Observed weighted squared ratio {observed/base:.7f} > 1/131072")


if __name__ == "__main__":
    nullity = {l: harmonic_nullity(l) for l in range(2, 17)}
    assert {l: v for l, v in nullity.items() if v} == {2: 1, 5: 1}
    print("Modular harmonic-divisor rank through degree 16 leaves only 2 and 5")
    angular()
    support()
