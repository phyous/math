"""Direct Stokes sums in fixed sky bases. Synthetic slabs, no fitted data."""
from math import pi, sin, cos, sqrt
from cmath import exp


def circle(reverse=False, bias=0., n=1800):
    h = 2*pi/n
    for j in range(n):
        z = h*(j+.5)
        s, t = (-1, 2*pi-z) if reverse else (1, z)
        yield h, s*(cos(t)+bias), s*sin(t), sin(t)+bias*(t-(2*pi if reverse else 0)), 1-cos(t)


def insert(reverse=False, n=1800):
    # Parametric curve in primitive space; physical depth is arclength.
    for j in range(n//4):
        yield 2/n, 1., 0., (j+.5)*2/n, 0.
    for j in range(n):
        t = (j+.5)/n
        t, s = (1-t, -1) if reverse else (t, 1)
        u, w = t*(1-t), 2*t-1
        dx, dy = -w, 8*u**2*(2*u-3*w*w)
        v = sqrt(dx*dx+dy*dy)
        yield v/n, s*dx/v, s*dy/v, .5+u, 8*u**3*w
    for j in range(n//4):
        yield 1/n, -1., 0., .5-(j+.5)/n, 0.


def data(rows, c, phi, k):
    a, b = cos(phi), sin(phi)
    pol, intensity, rm, helicity = 0j, 0., 0., 0.
    # Also directly integrate the tensor component invisible to a
    # normal-only fit, for comparison to the one-cone identity.
    w1, w2 = 0j, 0j
    for h, x, y, u, v in rows:
        par, perp = a*x+b*y, -b*x+a*y
        ds = h*exp(1j*k*(a*u+b*v))
        pol += ds*(c*par+1j*perp)**2
        intensity += h*(c*c*par*par+perp*perp)
        rm += h*par
        helicity += h*(x*v-y*u)
        w1 += ds*((1+c*c)*x*par - a*(x*x+y*y))
        w2 += ds*((1+c*c)*y*par - b*(x*x+y*y))
    return pol, intensity, rm, helicity, w1, w2


def run():
    twin_error = cone_error = 0.
    for family in circle, insert:
        rows, alt = list(family()), list(family(True))
        for j in range(9):
            phi = 0.41*j
            a, b = cos(phi), sin(phi)
            for k in [0., .3, 3., 11., 17.]:
                c = .57
                one, two = data(rows, c, phi, k), data(alt, c, phi, k)
                twin_error = max(twin_error, *(abs(u-v) for u,v in zip(one[:3],two[:3])))
                p = one[0]
                q = data(rows, c, phi+pi, k)[0].conjugate()
                r, s = (p+q)/2, (1+c*c)*(p-q)/(4j*c)
                cone_error = max(cone_error, abs(r*a-s*b-one[4]), abs(r*b+s*a-one[5]))
                if family is circle:
                    assert abs(one[3]+2*pi) < 1e-11 and abs(two[3]-2*pi) < 1e-11
                else:
                    assert abs(one[2]-.25*a) < 1e-11 and abs(one[3]+two[3]) < 1e-11
                    assert abs(one[3]+4/315) < 1e-10
        p0 = data(rows, .57, .1, 0.)[0]
        variation = max(abs(data(rows, .57, .1, k)[0]-p0) for k in [1.,2.,3.,4.])
        assert variation > .1
        print(f"{family.__name__}  polarized change {variation:.6f}  integral {one[3]:+.6f} vs {two[3]:+.6f}")
    assert twin_error < 1e-11 and cone_error < 1e-11
    print(f"twin residual {twin_error:.2e}  one-cone residual {cone_error:.2e}")
    # Global reversal fails if F does not close.
    p = data(circle(bias=.2), .57, 0., 2.)[0]
    q = data(circle(True, .2), .57, 0., 2.)[0]
    assert abs(q-exp(-.8j*pi)*p) < 1e-11 and abs(p-q) > 1.
    print(f"biased open-path control difference {abs(p-q):.6f}")


if __name__ == "__main__":
    run()
