"""Starspot masks. Exact rational rank, independent surface quadrature."""
from fractions import Fraction as F
from math import acos, comb, cos, fsum, log, pi, sqrt

S, C = F(4, 5), F(3, 5)


def rank(a):
    a = [list(row) for row in a]
    n = 0
    for j in range(len(a[0])):
        i = next((r for r in range(n, len(a)) if a[r][j]), None)
        if i is None:
            continue
        a[i], a[n] = a[n], a[i]
        for k in range(n+1, len(a)):
            if a[k][j]:
                z = a[k][j]/a[n][j]
                a[k] = [v-z*w for v, w in zip(a[k], a[n])]
        n += 1
    return n


def reduced(m, r):
    # Differentiate (1-x²)^(m-1/2) without expanding the square root.
    h = m-r-1
    p = [F(1)]
    for k in range(h):
        nxt = [F()]*(k+2)
        for j, v in enumerate(p):
            if j:
                nxt[j-1] += j*v
            nxt[j+1] -= (j+2*m-1-2*k)*v
        p = nxt
    # Homogenize the result in z and sqrt(1-z²).
    poly = [F()]*(h+1)
    for j, v in enumerate(p):
        for k in range((h-j)//2+1):
            poly[j+2*k] += v*(-C/S)**j*(-1)**k*comb((h-j)//2, k)
    if r == 2:
        return [-2/S*(S*S*x-y) for x, y in
                zip(poly+[0, 0], [0, 0]+poly)]
    return poly


def coefficient_rows(L, m, u):
    A, B = reduced(m, 1), reduced(m, 2)
    cols = []
    for j in range(L-m+1):
        p, factor = (A, 1-u) if (j-m) % 2 == 0 else (B, u)
        col = [F()]*L
        for k, v in enumerate(p):
            col[j+k] = v*factor
        cols.append(col[::2])
    return list(zip(*cols))


def ranks():
    for L in range(3, 23):
        full = 0
        for m in range(3, L+1):
            x = coefficient_rows(L, m, F(2, 5))
            y = coefficient_rows(L, m, F(4, 5))
            defect = L-m+1-rank(x)
            assert defect == max(0, L//2-m+1)
            assert rank(x+y) == L-m+1
            full += 2*defect
        assert full == (L//2-1)*(L//2-2)
        if L in (5, 6, 12, 22):
            print(f"L={L:2d}  exact real nullity in m>=3   one band {full}, two bands 0")


def gauss(n):
    for i in range(1, n+1):
        z = cos(pi*(i-.25)/(n+.5))
        for _ in range(25):
            a, b = 0, 1
            for k in range(1, n+1):
                a, b = b, ((2*k-1)*z*b-(k-1)*a)/k
            d = n*(a-z*b)/(1-z*z)
            if abs(b/d) < 4e-16:
                break
            z -= b/d
        yield (z+1)/2, 1/((1-z*z)*d*d)


QUAD = list(gauss(104))
s, c, u = float(S), float(C), .4


def longitude(m, a, b, r):
    # Integrate mu_+^r against the actual longitudinal cosine.
    # The u² substitution smooths the grazing end of the visible arc.
    if b <= -a:
        return 0.
    phi = acos(max(-1., -b/a))
    def integrand(u):
        theta = phi*(1-u*u)
        mu = max(0., a*cos(theta)+b)
        return 4*phi*u*mu**r*cos(m*theta)
    return fsum(w*integrand(x) for x, w in QUAD)


def angular(z, m, slope, fractional=0):
    a, b = s*sqrt(1-z*z), c*z
    return ((1-slope-fractional)*longitude(m, a, b, 1)
            +slope*longitude(m, a, b, 2)
            +fractional*longitude(m, a, b, 1.5))


def witness():
    def p(x):
        return 2*u*x*(s*s-x*x)+5*(1-u)*c*x*x
    def residual(slope, frac):
        return max(abs((1-z*z)**1.5 *
                       (p(z)*angular(z, 3, slope, frac)+
                        p(-z)*angular(-z, 3, slope, frac)))
                   for z in (j/37 for j in range(1, 37)))
    invisible = residual(u, 0)
    second = residual(.8, 0)
    fractional = residual(u, .2)
    assert invisible < 2e-14 and min(second, fractional) > 1e-5
    print(f"Direct paired latitude residuals  original {invisible:.2g},"
          f" second band {second:.6f}, fractional {fractional:.6f}")


def edge():
    # Directly integrate the top mode for both even and odd cutoffs.
    omega, shear = 1., .72
    for L, root2 in [(4, 1/6), (5, 1/8)]:
        width = L*shear*s*s
        def top(d):
            z = sqrt(d/(L*shear))
            return angular(z, L, u)+angular(-z, L, u)
        lo, hi = 0., .999*width
        sign = top(lo)
        assert sign*top(hi) < 0
        for _ in range(44):
            mid = (lo+hi)/2
            if top(mid)*sign > 0:
                lo = mid
            else:
                hi = mid
        y = (lo+hi)/(2*width)
        c2 = root2*(1-y)/(y*(1-root2))
        inferred = width/(L*(1-c2))
        assert width > omega and abs(c2-c*c) < 5e-11
        assert abs(inferred-shear) < 5e-11
        print(f"Top mode L={L}  recovered cos(i)={sqrt(c2):.9f}, shear={inferred:.9f}")


def logarithm():
    # Direct second derivative of the mu^(3/2) longitude mask.
    # At m=3 the predicted log(1/d) coefficient is -3 sqrt(2)/4.
    def second(d):
        return .75*longitude(3, 1., 1.-d, -.5)
    slope = (second(1e-6)-second(1e-4))/log(100)
    assert abs(slope+3*sqrt(2)/4) < .005
    print(f"Grazing second derivative, logarithmic slope {slope:.6f}")


if __name__ == "__main__":
    ranks()
    witness()
    edge()
    logarithm()
