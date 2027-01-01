"""Unaliased finite checks for a cyclic three-shear initial condition.

Each Fourier coefficient is i times a real vector, odd under k -> -k.
Every comparison uses rational arithmetic. No time series is extrapolated.
"""

from fractions import Fraction as F
from itertools import product

zero = (0, 0, 0)


def dot(a, b):
    return sum(i * j for i, j in zip(a, b))


def plus(a, b):
    return tuple(i + j for i, j in zip(a, b))


def mul(c, a):
    return tuple(c * i for i in a)


def cross(a, b):
    return tuple(a[j - 2] * b[j - 1] - a[j - 1] * b[j - 2] for j in range(3))


def square(k):
    return dot(k, k)


def project(k, a):
    return plus(a, mul(-F(dot(k, a), square(k)), k))


cutoff = 2
modes = {
    k
    for k in product(range(-cutoff, cutoff + 1), repeat=3)
    if 0 < square(k) <= cutoff**2
}
assert len(modes) == 32
low = {k for k in modes if square(k) <= 1}
assert all(square(plus(k, l)) <= 4 for k, l in product(low, low))
octave = modes - low
assert min(map(square, octave)) == 2


def launch(amplitude):
    A = {}
    for j, s in product(range(3), [-1, 1]):
        k = tuple(int(j == i) * s for i in range(3))
        A[k] = tuple(-F(s, 2) * amplitude * int((j - i) % 3 == 1) for i in range(3))
    assert set(A) == low
    return A


def taylor(gamma, scale, with_curl=False, order=7):
    # scale=1 uses physical variables. scale=2 is grid normalization.
    series = [launch(gamma / scale)]
    outside = []
    for n in range(order):
        term = {k: mul(-F(square(k), scale**2), u) for k, u in series[n].items()}
        convolution = {}
        for j in range(n + 1):
            for k, a in series[j].items():
                for l, b in series[n - j].items():
                    r = plus(k, l)
                    if r == zero:
                        continue
                    if with_curl:
                        c = mul(-1, cross(a, cross(l, b)))
                    else:
                        c = mul(dot(r, b), a)
                    convolution[r] = plus(convolution.get(r, zero), c)
        omitted = {}
        for r, z in convolution.items():
            P = mul(F(1, scale), project(r, z))
            if r in modes:
                term[r] = plus(term.get(r, zero), P)
            elif P != zero:
                omitted[r] = P
                assert 4 < square(r) <= 16
        term = {k: mul(F(1, n + 1), z) for k, z in term.items() if z != zero}
        for k, a in term.items():
            assert k in modes and dot(k, a) == 0
            assert term[mul(-1, k)] == mul(-1, a)
        series.append(term)
        outside.append(omitted)
    return series, outside


def coeff(series, n, modes, gradient=False):
    return sum(
        dot(a, series[n - j].get(k, zero)) * (square(k) if gradient else 1)
        for j in range(n + 1)
        for k, a in series[j].items()
        if k in modes
    )


def verify_coefficients(gamma):
    a, err = taylor(gamma, 1)
    b, err2 = taylor(gamma, 1, True)
    c, scaled_err = taylor(gamma, cutoff)
    assert a == b and err == err2
    for n, t in enumerate(a):
        assert c[n] == {k: mul(F(1, cutoff ** (2 * n + 1)), v) for k, v in t.items()}
    assert not err[0] and err[1]
    for n, res in enumerate(err):
        assert scaled_err[n] == {
            k: mul(F(1, cutoff ** (2 * n + 3)), v) for k, v in res.items()
        }
        assert (n + 1) * coeff(a, n + 1, modes) + 2 * coeff(a, n, modes, True) == 0
    assert coeff(a, 0, modes) == F(3, 2) * gamma**2
    assert coeff(a, 0, octave) == 0 and coeff(a, 1, octave) == 0
    assert coeff(a, 2, octave) == F(3, 4) * gamma**4
    # grid volume carries an additional factor cutoff^3
    for n in range(8):
        assert cutoff**3 * coeff(c, n, octave) == cutoff * coeff(
            a, n, octave
        ) / cutoff ** (2 * n)
    print(
        "gamma",
        gamma,
        "order",
        len(a) - 1,
        "nonzero coefficients",
        sum(map(len, a)),
        "first omitted projected product modes",
        len(err[1]),
    )


def certificate():
    # Use classical 3.141 < pi < 22/7, 2.71 < e, sqrt(2) < 1.415.
    plo, phi, elo, s2 = F(3141, 1000), F(22, 7), F(271, 100), F(1415, 1000)
    c, E = F(3, 5), F(194, 10)
    assert s2**2 > 2
    assert 32 / (2 * plo) ** 3 < c**4
    assert F(3, 2) * (2 * phi) ** 3 < E**2
    assert F(5, 4) * (c * E) ** 8 < 12**8
    assert s2 * (c * E) ** 2 / elo < 71
    assert 5 * c**8 < F(3, 4) ** 8
    # Heat constant from Section 2.
    assert 16 * elo**2 * (8 * plo) ** 3 > 6**8
    r = F(17, 100)
    passed = []
    for j in range(1, 26):
        gamma = F(j, 1000)
        A, h = 12 * gamma, 71 * gamma**2
        G = 3 * h * (2 * A + F(3, 4) * h)
        lhs = F(4, 3) * (G + 2 * A * r + r * r)
        if lhs < r:
            passed.append(j)
        if j in (10, 15, 16, 17, 18, 19, 20, 25):
            print(
                f"gamma {float(gamma):.3f} upper bound {float(lhs):.9f} tested at {float(r):.2f}"
            )
        if j == 17:
            assert lhs < F(166, 1000)
        if j == 18:
            assert lhs > F(177, 1000)
    assert passed == list(range(1, 18))
    print("certificate passed for 17 of 25 enclosures")


if __name__ == "__main__":
    certificate()
    for amplitude in (F(17, 1000), F(1), F(-2, 3)):
        verify_coefficients(amplitude)
