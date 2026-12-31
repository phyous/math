"""Exact-dynamics controls independent of the layer expansion in the paper."""
from cmath import exp
from fractions import Fraction as F
from math import copysign, sqrt, pi, fsum, log2


def jacobi(H):
    """Eigenvectors as columns, real symmetric matrix of order 2 or 3."""
    n = len(H)
    V = [[float(i == j) for j in range(n)] for i in range(n)]
    for _ in range(70):
        x, y = max(((i, j) for i in range(n) for j in range(i+1, n)),
                   key=lambda ij: abs(H[ij[0]][ij[1]]))
        off = H[x][y]
        if abs(off) < 1e-15:
            break
        z = (H[y][y]-H[x][x])/(2*off)
        t = copysign(1, z)/(abs(z)+sqrt(1+z*z))
        c = 1/sqrt(1+t*t)
        s = t*c
        H[x][x] -= t*off
        H[y][y] += t*off
        H[x][y] = H[y][x] = 0.
        for i in range(n):
            if i not in (x, y):
                a, b = H[i][x], H[i][y]
                H[i][x] = H[x][i] = c*a-s*b
                H[i][y] = H[y][i] = s*a+c*b
            a, b = V[i][x], V[i][y]
            V[i][x], V[i][y] = c*a-s*b, s*a+c*b
    else:
        raise AssertionError("Convergence")
    return [H[j][j] for j in range(n)], V


def probability(k, layers, q=(2/3, 2/3, 1/3), d=(0, 1, 3), inc=1):
    # Layers are listed from the detector toward the source.
    axis = range(len(q))
    state = [float(j == inc) for j in axis]
    for width, value in reversed(layers):
        H = [[(k*d[j] if j == i else 0.)+value*q[i]*q[j]
              for j in axis] for i in axis]
        w, V = jacobi(H)
        coeff = [exp(-1j*width*w[j])*sum(V[i][j]*state[i] for i in axis)
                 for j in axis]
        state = [sum(V[i][j]*coeff[j] for j in axis) for i in axis]
    assert abs(sum(abs(v)**2 for v in state)-1) < 1e-12
    return abs(sum(q[j]*state[j] for j in axis))**2


def collision():
    # The two active gaps are 1 and 2. There are collisions at 2 and 4.
    layers = [(1, 2.), (1, .5), (2, 1.5)]
    A, B = 32/81, -4/81
    def trial(cycles):
        n = 48
        y = []
        for i in range(n):
            k = 2*pi*(cycles+i/n)
            y.append(k*(probability(k, layers)-4/9))
        coeff = [sum(y[j]*exp(-2j*pi*w*j/n) for j in range(n))/n
                 for w in range(10)]
        terminal = coeff[0].real/(A+B)
        values = [terminal]
        prev = 0
        column = 0.
        remainder = coeff.copy()
        consistency = []
        for point in (1, 2, 4):
            column += values[-1]*(point-prev)
            jump = 2*remainder[point]/A
            consistency.append(abs(jump.imag))
            remainder[2*point] -= B/2*jump.real*exp(-1j*column/3)
            values.append(values[-1]+jump.real)
            prev = point
        err = max(max(abs(x-y) for x, y in zip(values, [2, .5, 1.5, 0])),
                  abs(remainder[8]), max(consistency))
        assert min(abs(coeff[w]) for w in (1, 2, 4, 8)) > .01
        return values, err
    coarse, err1 = trial(200)
    fine, err2 = trial(12000)
    assert err2 < 4e-4 and err2 < err1/10
    print("Three-state collision reconstruction", [round(x, 6) for x in fine])
    print(f"Maximum residual, 200 to 12000 cycles   {err1:.3g} to {err2:.3g}")
    assert max(abs(probability(k, layers)-probability(k, layers[::-1]))
               for k in (1, 2, 4, 12)) > .025


def narrow_pairs():
    # Complementary pulses over [0,eps] match their first x-moments.
    # Constant-height vacuum covers the remaining length.
    slopes, errors = [], []
    for n in range(2, 8):
        eps = 2.**(-n)
        x = eps/sqrt(2)
        v = [(x, 1.), (eps-x, 0.), (1-eps, 0.)]
        w = [(x, 0.), (eps-x, 1.), (1-eps, 0.)]
        assert abs(x*x-(eps*eps-x*x)) < 1e-15
        errors.append(max(abs(probability(k, v)-probability(k, w))
                          for k in (.5, 1., 1.5, 2., 2.5)))
        if len(errors) > 1:
            slopes.append(log2(errors[-2]/errors[-1]))
    assert abs(slopes[-1]-4) < .01
    assert errors[-1] > 1e-12
    print("Three-layer finite-window decay powers", [round(t, 5) for t in slopes])


def concentrating():
    # Exact short-layer propagator versus the limiting full-band ratio.
    a, b = F(32, 81), F(-8, 81)
    ratio = a*a+a*b+b*b/2
    assert ratio == F(800, 6561)
    limit = pi/2*float(ratio)
    # Use t=k*eps with step 1/16 from 0 to 250.
    def estimate(eps):
        return fsum(((probability((i+.5)/16/eps, [(eps, 1)])-4/9)/eps)**2
                    for i in range(4000))/16
    err = abs(estimate(1/32768)-limit)
    assert err < .0012
    print(f"Concentrating layer, scaled energy up to 250 within {err:.5f} of {limit:.6f}")


if __name__ == "__main__":
    collision()
    narrow_pairs()
    concentrating()
