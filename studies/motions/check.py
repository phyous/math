"""Two independent checks for Hamiltonian motion. Python standard library only."""
from fractions import Fraction as Q
from math import atan2, cos, sin, dist, pi, exp, sqrt
from random import Random


def w(a, b):
    return sum(a[j]*b[j+1]-a[j+1]*b[j] for j in range(0, len(a), 2))


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def minus(a, b):
    return tuple(x-y for x, y in zip(a, b))


def scale(c, a):
    return tuple(c*x for x in a)


def loop(n, time, theta, theta_end=1.42):
    """An embedded loop whose first plane is contracted and second plane winds."""
    s = theta_end*time
    a, b = cos(s), sin(s)/sqrt(n)
    ad, bd = -theta_end*sin(s), theta_end*cos(s)/sqrt(n)
    c, d, e, f = cos(theta), sin(theta), cos(n*theta), sin(n*theta)
    z = (a*c, a*d, b*e, b*f)
    vel = (ad*c, ad*d, bd*e, bd*f)
    tangent = (-a*d, a*c, -n*b*f, n*b*e)
    return z, vel, tangent


def loop_hamiltonian(n, t, z, r):
    """Smooth radial cutoff with speed-controlled sup norm."""
    if z[0]**2+z[1]**2 < 0.01:
        return 0.
    center, vel, _ = loop(n, t, atan2(z[1], z[0]))
    d = dist(z, center)/r
    if d >= 1:
        return 0.
    # Smooth, equal to one at zero and flat to all orders at one.
    return exp(-(d*d)/(1-d*d))*w(vel, minus(z, center))


def run_loops():
    rng = Random(27)
    residual = 0.
    tests = 0
    for n in (1, 7, 32, 113):
        for k in range(17):
            t = k/16
            r = .02/(1+k%4)
            for theta in (-pi, 0, pi-1e-9, *(rng.uniform(-pi, pi) for _ in range(9))):
                x, v, tangent = loop(n, t, theta)
                # The period in the action one-form is π times this value.
                assert abs(w(x, tangent)-1) < 1e-13
                assert abs(w(v, tangent)) < 1e-13
                assert abs(loop_hamiltonian(n, t, x, r)) < 1e-11
                step = 1e-8
                DH = []
                for j in range(4):
                    delta = tuple(step*int(i == j) for i in range(4))
                    h1 = loop_hamiltonian(n, t, add(x, delta), r)
                    h0 = loop_hamiltonian(n, t, minus(x, delta), r)
                    DH.append((h1-h0)/(2*step))
                field = (DH[1], -DH[0], DH[3], -DH[2])
                residual = max(residual, dist(field, v))
                for _ in range(3):
                    dx = tuple(rng.uniform(-r, r) for _ in range(4))
                    assert abs(loop_hamiltonian(n, t, add(x, dx), r)) <= 1.42*r
                tests += 1
    assert residual < 4e-7
    # Scaling in a single coordinate pair would change the period.
    point, vel, tangent = loop(32, .6, .7)
    assert abs(w(point[:2], tangent[:2])-1) > .3
    assert abs(w(vel[:2], tangent[:2])) > .3
    return tests, residual


def trajectories(z, t, speed, curv, drift):
    """A nonlinear shear after translation, with its source primitive."""
    u = add(z, scale(t, speed))
    udot = speed
    out = []
    vel = []
    value = w(speed, z)
    for j, c in enumerate(curv):
        x, p = u[2*j:2*j+2]
        dx, dp = udot[2*j:2*j+2]
        out.extend((x, p + c*t*x*x))
        vel.extend((dx, dp+c*x*x+2*c*t*x*dx))
        value -= c*x**3/3
    # Subtract a moving reference path v=t² drift.
    v, dv = scale(t*t, drift), scale(2*t, drift)
    reduced, d_reduced = minus(out, v), minus(vel, dv)
    residual = value - w(dv, reduced)
    return (tuple(out), tuple(vel), value), (reduced, d_reduced, residual)


def run_pairs():
    """Differentiate source values exactly by fourth-order finite differences."""
    rng = Random(67)
    def x():
        return Q(rng.randrange(-20, 21), 17)
    step = Q(1, 33)
    count = 0
    for D in (2, 4, 8, 12):
        vec = lambda: tuple(x() for _ in range(D))
        for _ in range(30):
            z, u, v, drift, speed = (vec() for _ in range(5))
            t = abs(x()) % 1
            curv = tuple(x() for _ in range(D//2))
            def local(pos):
                return trajectories(pos, t, speed, curv, drift)
            for part in (0, 1):
                g, gt, h = local(z)[part]
                def differential(direction):
                    # These formulas are exact for the degree ≤3 expressions.
                    terms = [(coef, local(add(z, scale(m*step, direction)))[part])
                             for m, coef in [(-2, 1), (-1, -8), (1, 8), (2, -1)]]
                    dg = tuple(sum(c*row[0][j] for c, row in terms)/(12*step)
                               for j in range(D))
                    dh = sum(c*row[2] for c, row in terms)/(12*step)
                    return dg, dh
                gu, hu = differential(u)
                gv, hv = differential(v)
                assert w(gu, gv) == w(u, v)
                assert hu == w(gt, gu) and hv == w(gt, gv)
                count += 1
            assert local(z)[0][2] == local(z)[1][2]+w(scale(2*t, drift),local(z)[1][0])
    return count


def budgets():
    tests = 0
    for n in range(1, 51):
        M = Q(2*n**3, 5)
        r = Q(1, (n+1)**7)
        e, l = r, Q(0)
        for j in range(2*n+2):
            assert e == (1+6*j)*r
            assert l == (2*M*(3*j*j+j)+2*j)*r
            e, l = e+6*r, l+2*M*(e+3*r)+2*r
            tests += 1
    return tests


if __name__ == "__main__":
    print("loop checks, max field error", run_loops())
    print("exact shear/translation pairs", run_pairs())
    print("dimension budgets", budgets())
