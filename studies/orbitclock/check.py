"""Doppler identifiability. Exact variational jets in Cartesian coordinates."""
from fractions import Fraction as F
from math import cos, sin, sqrt, factorial

N = 10
ZERO = [F()]*(N+1)
ONE = [F(1)]+ZERO[1:]


def add(*a):
    return [sum(v) for v in zip(*a)]


def scale(a, z):
    return [v*z for v in a]


def mul(a, b):
    return [sum(a[j]*b[k-j] for j in range(k+1)) for k in range(N+1)]


def dot(v, w):
    return add(*(mul(x, y) for x, y in zip(v, w)))


def power(a, exponent, constant):
    # a h' = exponent a' h for h=a**exponent.
    h = [constant]
    for n in range(1, N+1):
        h.append(sum(((exponent+1)*j-n)*a[j]*h[n-j] for j in range(1, n+1))
                 /(n*a[0]))
    return h


def derivative(v):
    return [k*v[k] for k in range(1, N+1)]


def det(A):
    A = [list(row) for row in A]
    result = F(1)
    for i in range(len(A)):
        j = next((k for k in range(i, len(A)) if A[k][i]), None)
        if j is None:
            return F()
        if i != j:
            A[i], A[j] = A[j], A[i]
            result = -result
        result *= A[i][i]
        for k in range(i+1, len(A)):
            c = A[k][i]/A[i][i]
            A[k] = [x-c*y for x, y in zip(A[k], A[i])]
    return result


def variational():
    # a=10, e=3/5, n=Omega=1, M(0)=0. The eccentric anomaly is
    # never evaluated. Integrate Taylor coefficients from Newton's ODE.
    u = [F(3, 5), 0, F(4, 5)]
    v = [F(-16, 25), F(3, 5), F(12, 25)]
    mu = 1000
    r = [[4*x, 20*y]+ZERO[2:] for x, y in zip(u, v)]
    for k in range(N-1):
        h = power(dot(r, r), F(-3, 2), F(1, 64))
        for x in r:
            x[k+2] = -mu*mul(x, h)[k]/((k+1)*(k+2))
    r2 = dot(r, r)
    assert r2[0] == 16 and r2[1] == 0 and r2[2] == 150
    h = power(r2, F(-3, 2), F(1, 64))
    g = power(r2, F(-5, 2), F(1, 1024))
    rho, H = F(7, 5), F(49, 20)
    C = [F((-1)**(k//2), factorial(k)) if k%2 == 0 else F()
         for k in range(N+1)]
    S = [F((-1)**(k//2), factorial(k)) if k%2 else F()
         for k in range(N+1)]
    station = [scale(C, rho), scale(S, rho), scale(ONE, H)]
    sep = [add(x, scale(y, -1)) for x, y in zip(r, station)]
    Q = dot(sep, sep)
    assert Q[0] == F(25, 16)
    d = power(Q, F(1, 2), F(5, 4))
    idist = power(Q, F(-1, 2), F(4, 5))
    assert mul(d, d) == Q and mul(d, idist) == ONE
    cols = []
    for axis in range(7):
        # Three Cartesian positions, three velocities, one central mass.
        dr = [ZERO.copy() for _ in range(3)]
        if axis < 6:
            dr[axis % 3][axis//3] = F(1)
        for k in range(N-1):
            proj = mul(dot(r, dr), g)
            for i in range(3):
                acc = -mu*mul(dr[i], h)[k]+3*mu*mul(r[i], proj)[k]
                if axis == 6:
                    acc -= mul(r[i], h)[k]
                dr[i][k+2] = acc/((k+1)*(k+2))
        cols.append(derivative(mul(dot(sep, dr), idist)))
    # Variation in the observer spin, gain and constant offset.
    ds = [[j*v for j, v in enumerate(x)] for x in station[:2]]+[ZERO]
    cols += [derivative(scale(mul(dot(sep, ds), idist), -1)),
             derivative(d), ONE[:-1]]
    full = det(cols)
    fixed = det([col[:6] for col in cols[:6]])
    assert full and fixed
    # The leading Taylor determinant for 10 equally spaced times j*h
    # contains the Vandermonde factor h^45 and this exact constant.
    vand = det([[F(i**j) for j in range(N)] for i in range(N)])
    assert vand == prod_factorials(N)
    print("Resonant 10-parameter Doppler jet determinant", full)
    print("Six-state jet determinant", fixed)
    print("Short-arc determinant scales as spacing^45, leading factor", float(vand*full))


def prod_factorials(n):
    result = 1
    for k in range(n):
        result *= factorial(k)
    return result


def value(t, a, e, n, spin, h, sign=1):
    # Tilt the orbital plane about the x axis when sign != 0.
    E = n*t
    for _ in range(15):
        E -= (E-e*sin(E)-n*t)/(1-e*cos(E))
    cp, sp = (1, 0) if not sign else (.6, sign*.8)
    b = sqrt(1-e*e)
    w = n/(1-e*cos(E))
    y = a*b*sin(E)
    dy = a*b*cos(E)*w
    gap = [a*(cos(E)-e)-cos(spin*t), cp*y-sin(spin*t), sp*y-h]
    vel = [-a*sin(E)*w+spin*sin(spin*t), cp*dy-spin*cos(spin*t), sp*dy]
    return sum(x*y for x, y in zip(gap, vel))/sqrt(sum(x*x for x in gap))


def controls():
    epochs = [i/37 for i in range(1, 101)]
    def error(u, v):
        return max(abs(value(t, *u)-value(t, *v)) for t in epochs)
    assert error((4, 0, .75, 1, .5, 0), (4, 0, 1.25, 1, .5, 0)) < 1e-14
    assert error((4, .3, .75, 1, 0, 1), (4, .3, .75, 1, 0, -1)) < 1e-14
    assert error((4, .3, .75, 1, .5, 0), (4, .3, 1.25, 1, .5, 0)) > .1
    assert error((4, .3, .75, 1, .5, 1), (4, .3, .75, 1, .5, -1)) > .1
    print("Circular frequency alias and equatorial reflection reproduced and broken")


if __name__ == "__main__":
    variational()
    controls()
