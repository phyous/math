"""Check the stacked shear mechanism by differentiating in Eulerian space.

Use rational complex Fourier coefficients represented by pairs. For each
axial circular polarization, push the vector through a shear, differentiate
twice with respect to the physical coordinates at the image point, and
pull it back. This tests the signs and the high transverse frequencies in
the *averaged* diffusion. It does not replace the periodic spectral proof.
"""

from fractions import Fraction as F
from itertools import product

zero = (0, 0)


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def mul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def plus(a, b):
    r = a.copy()
    for k, z in b.items():
        r[k] = add(r.get(k, zero), z)
        if r[k] == zero:
            del r[k]
    return r


def scale(z, a):
    return {k: mul(z, v) for k, v in a.items() if z != zero and v != zero}


def times(a, b):
    r = {}
    for k, z in a.items():
        for l, v in b.items():
            r[k + l] = add(r.get(k + l, zero), mul(z, v))
    return {k: z for k, z in r.items() if z != zero}


def response(axis, waves, field, n, f):
    # x has Fourier index n. Initially the other two indices vanish.
    # A shear depending only on coordinate 'axis' preserves this ansatz
    # with arbitrary Fourier indices in 'axis'.
    sin = {s * k: (0, -s * b * f / 2) for k, b in waves for s in (-1, 1)}
    cos = {s * k: (b * f / 2, 0) for k, b in waves for s in (-1, 1)}
    w = (sin, {}, cos) if axis == 1 else (cos, sin, {})
    pushed = [plus(c, times(h, field[axis])) for c, h in zip(field, w)]

    def physical_derivative(c):
        ordinary = {k: mul((0, k), v) for k, v in c.items() if k}
        return plus(ordinary, scale((0, -n), times(w[0], c)))

    lap = [
        plus(physical_derivative(physical_derivative(c)), scale((-n * n, 0), c))
        for c in pushed
    ]
    return [plus(v, times(scale((-1, 0), h), lap[axis])) for v, h in zip(lap, w)]


def norm2(z):
    return z[0] ** 2 + z[1] ** 2


def verify(N, n, sign):
    # A substack with rational amplitudes, k b² = 1 per occupied scale.
    waves = [(4 ** (N + j), F(1, 2 ** (N + j))) for j in range(1, N + 1)]
    bsum = sum(b for k, b in waves)
    total = sum(b * b for k, b in waves)
    sigma = sum(k * b * b for k, b in waves)
    assert sigma == N
    field = [{}, {0: (1, 0)}, {0: (0, sign)}]
    result = [scale((n * n, 0), c) for c in field]
    tail = F(0)
    for axis in (1, 2):
        # Each shear has integral zero and integrated square one. A shear
        # of either sign gives a polynomial response of degree at most two.
        p, m, d, h = (response(axis, waves, field, n, f) for f in (1, -1, 2, -2))
        for j in range(3):
            even = scale((F(1, 2), 0), plus(p[j], m[j]))
            assert plus(d[j], h[j]) == plus(
                scale((8, 0), even), scale((6 * n * n, 0), field[j])
            )
            assert plus(d[j], scale((-1, 0), h[j])) == scale(
                (2, 0), plus(p[j], scale((-1, 0), m[j]))
            )
            result[j] = plus(result[j], {0: even[0]} if 0 in even else {})
            tail += sum(F(norm2(z), 1 + n * n + k * k) for k, z in even.items() if k)
    coefficient = -(1 + total) * n**2 + sign * sigma * n
    assert result == [scale((coefficient, 0), c) for c in field]
    # Both non-mean shear outputs have distinct transverse directions.
    assert tail <= 32 * (1 + n * n) * bsum**4
    return coefficient


if __name__ == "__main__":
    cases = 0
    for N, n, sign in product((1, 2, 4, 8, 12), (1, 2, 4, 6), (-1, 1)):
        coefficient = verify(N, n, sign)
        if N == 2 * n and sign == 1:
            print("scales, axial index, mean response", N, n, float(coefficient))
        cases += 1
    print("Exact stacked shear tests", cases)
