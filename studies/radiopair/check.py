"""Check cold-plasma fold rays, the chirp and a local coherent wave integral."""
from cmath import exp
from fractions import Fraction as F
from math import pi, sqrt

PRODUCT = 10**6  # reference frequency times the delay unit


def formula(t, a):
    x = t+a*t*t
    column = t*t/2 + (3*a-1)*t**3/3 + a*(a-1)*t**4/2
    grad = t+(a-1)*t*t
    return x, column, grad


def exact():
    for k in range(1, 21):
        t, a = F(k, 100), F(2, 3)
        y = t*t
        rays = [formula(t, a), formula(-t, a)]
        phases, groups = [], []
        for x, column, slope in rays:
            assert x-slope == y
            phases.append((x-y)**2/2-column)
            groups.append((x-y)**2/2+column)
        assert groups[0] == groups[1] == y-y*y/18
        assert phases[0]-phases[1] == -4*t**3/3
    print("Twenty exact ray-pair cancellations")


def roots(y, f, a=2/3):
    scale = 1/f**2
    q = a+(1-a)*scale
    d = sqrt((1-scale)**2+4*q*y)
    return [(scale-1+d)/(2*q), (scale-1-d)/(2*q)]


def rays(y, f, a=2/3):
    phase, group, mu, amplitude = [], [], [], 0j
    scale = 1/f**2
    for t in roots(y, f, a):
        x, column, slope = formula(t, a)
        assert abs(x-scale*slope-y) < 5e-15
        hess = 1-scale*(1+2*(a-1)*t)/(1+2*a*t)
        geo = .5*(x-y)**2
        phi = (geo-scale*column)*f*PRODUCT
        phase.append(phi)
        group.append(geo+scale*column)
        mu.append(1/abs(hess))
        amplitude += sqrt(mu[-1])*exp(2j*pi*phi)*(-1j if hess < 0 else 1)
    return phase[0]-phase[1], group[0]-group[1], sum(mu), amplitude


def field(y, f, count):
    # Direct integration over x. Recover t(x) by rationalizing the
    # quadratic root. The aperture contains both images and no other ray.
    a, scale = 2/3, 1/f**2
    start, end = formula(-.20, a)[0], formula(.20, a)[0]
    dx = (end-start)/count
    amp = 0j
    for j in range(count):
        x = start+(j+.5)*dx
        t = 2*x/(1+sqrt(1+4*a*x))
        z = max(0., (abs(t)-.15)/.05)
        aperture = 1-z**3*(10+z*(-15+6*z))
        col = .5*t*t + t**3/3 - t**4/9
        amp += aperture*exp(2j*pi*PRODUCT*f*(.5*(x-y)**2-scale*col))
    return amp*dx*sqrt(PRODUCT*f)*exp(-.25j*pi)


def scan(y):
    center = rays(y, 1)
    assert abs(center[1]) < 1e-16 and abs(center[2]-1/sqrt(y)) < 1e-12
    prediction = 1/sqrt(2*PRODUCT*sqrt(y)*(1-4*y/9))
    offsets = []
    for sign in [-1, 1]:
        lo, hi = 0., 2*prediction
        for _ in range(40):
            m = (lo+hi)/2
            if center[0]-rays(y, 1+sign*m)[0] > 1:
                hi = m
            else:
                lo = m
        assert abs(lo/prediction-1) < .01
        offsets.append(sign*lo)
    print(f"One-cycle fractional offsets {offsets}, leading magnitude {prediction:.9f}")
    for df in [-.002, -.001, 0., .001, .002]:
        f = 1+df
        scale = 1/f**2
        q = (2+scale)/3
        fold = -(1-scale)**2/(4*q)
        sep = 2*scale*sqrt((y-fold)/q)/q
        group = sep*(scale-1)*(scale*(scale+5)/(6*q*q)-4*(y-fold)/(9*q))
        _, delay, mag, amp = rays(y, f)
        assert abs(delay-group) < 1e-15
        # Phase derivative supplies the observable group delay.
        h = 1e-6
        deriv = (rays(y, f+h)[0]-rays(y, f-h)[0])/(2*h*PRODUCT)
        assert abs(deriv-delay) < 1e-10
        low, high = field(y, f, 50000), field(y, f, 100000)
        denom = sqrt(mag)
        err = abs(high-amp)/denom
        print(f"f={f:.3f}  delay {delay:+.7f}  local wave residual {err:.4g}")
        assert abs(low-high)/denom < 2e-8
        assert err < 3e-4
    _, change, _, _ = rays(y, 1, a=.68)
    assert abs(change - 4*(.68-2/3)*y**1.5) < 1e-15
    print("Perturbation at a=.68, central splitting in ns", change*1e6)


if __name__ == "__main__":
    exact()
    scan(.01)
