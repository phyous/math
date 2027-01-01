"""Exact Fourier-path certificate for helical waves. No external packages."""
from fractions import Fraction as F
from itertools import product

# A complex rational is a pair of Fractions. Velocity U has period 2*pi in
# time here. Time rescaling to a unit period is specified in the manuscript.
Z = (F(0), F(0))
ONE = (F(1), F(0))
ZERO = (Z, Z, Z)
O = (0, 0, 0)


def add(v, w):
    return (v[0] + w[0], v[1] + w[1])


def neg(v):
    return (-v[0], -v[1])


def mul(v, w):
    x, y = v
    r, s = w
    return (x*r - y*s, x*s + y*r)


def cross(v, w):
    return tuple(add(mul(v[(i+1) % 3], w[(i+2) % 3]),
                     neg(mul(v[(i+2) % 3], w[(i+1) % 3]))) for i in range(3))


def wave_modes():
    # U_y = sin(t)*(sin(y),0,cos(y))
    # U_z = sin(2t)*(cos(z),sin(z),0)
    for h, k in product((-1, 1), repeat=2):
        c = (F(0), F(-h, 4))
        s = (F(-h*k, 4), F(0))
        yield (h, k, 0), (s, Z, c)
        yield (2*h, 0, k), (c, s, Z)


waves = tuple(wave_modes())


def reachable(d):
    levels = [{O}]
    for _ in range(d):
        levels.append({(l+h, p+j, q+k) for l, p, q in levels[-1]
                       for (h, j, k), _ in waves})
    return levels


def column(xi, rate, col, d, levels):
    # Start in one transverse coefficient of the space-time mean, then
    # return to that mean for the first time at length 2,4,...,d.
    current = {O: tuple(ONE if i == col else Z for i in range(3))}
    result = ZERO
    count = 0
    for step in range(1, d+1):
        values = {}
        for (l, p, q), field in current.items():
            for (h, j, k), vel in waves:
                dest = l+h, p+j, q+k
                if dest not in levels[d-step]:
                    continue
                count += 1
                values[dest] = tuple(map(add, values.get(dest, ZERO),
                                         cross(vel, field)))
        current = {}
        for mode, tmp in values.items():
            l, p, q = mode
            # i*a*(xi,p,q) cross (U cross B), with a=1/2
            kvec = ((0, xi/2), (0, F(p, 2)), (0, F(q, 2)))
            v = cross(kvec, tmp)
            if mode == O:
                assert step % 2 == 0 and v[0] == Z
                result = tuple(map(add, result, v))
                continue
            c = rate + 4*(xi*xi+p*p+q*q)
            den = c*c+l*l
            current[mode] = tuple(mul((c/den, -l/den), value) for value in v)
    return result[1:], count


def certificate(xi, rate, d=6):
    assert 0 < xi <= F(1, 4) and rate >= 0 and d % 2 == 0
    levels = reachable(d)
    ((aa, ba), c1), ((ab, bb), c2) = (
        column(xi, rate, col, d, levels) for col in (1, 2))
    assert aa[1] == bb[1] == ab[0] == ba[0] == 0
    # Principal equation: (rate + mu*xi^2)I - feedback.
    z = rate+4*xi*xi
    A, D = z-aa[0], z-bb[0]
    B, C = -ab[1], -ba[1]
    det = A*D + B*C
    # The noncentral multiplier times curl has norm <= 1/4.
    # Every return has even length and the discarded lengths start at d+2.
    err = xi * F(1, 4)**(d+1) / (1-F(1, 16))
    rad = err*(abs(A)+abs(B)+abs(C)+abs(D))+2*err**2
    return det, rad, c1+c2


def main():
    # k=2048. Entry n gives lower and upper axial amplitude exponents in
    # millionths per time unit of the 2*pi-period description.
    bounds = [(10, 14), (21, 25), (29, 33), (36, 40), (40, 44),
              (43, 47), (45, 46), (43, 47), (40, 44), (35, 39),
              (28, 32), (19, 25), (8, 14)]
    count = 0
    for n, (lo, hi) in enumerate(bounds, 1):
        depth = 8 if n == 7 else 6
        x = F(n, 2048)
        lower, error_lo, n_lo = certificate(x, F(lo, 10**6), depth)
        upper, error_hi, n_hi = certificate(x, F(hi, 10**6), depth)
        count += n_lo+n_hi
        assert lower+error_lo < -F(1, 10**11)
        assert upper-error_hi > F(1, 10**11)
        print(f"n={n:2d}   {lo:2d} < 10^6 lambda < {hi:2d}   depth={depth}")
    print(f"{len(bounds)} positive brackets, {count} Fourier transitions")


if __name__ == "__main__":
    main()
