"""Exact Fourier-polynomial checks, plus independent direct visibility tests."""
from collections import Counter
from cmath import exp
from itertools import product
from math import cos, pi, sin, sqrt


def skies(sign):
    # Real-space atom locations expressed in the basis p,q of the manuscript.
    out = Counter()
    for i, j, h in product([0, 1], repeat=3):
        w = (2-i)*(2-j)*(3-2*h)
        out[sign*i + 2*h, -sign*j + 3*h] += w
    assert len(out) == 8 and sum(out.values()) == 36
    return out


def translated_equal(a, b, sign):
    start = next(iter(a))
    for goal, w in b.items():
        if w != a[start]:
            continue
        x, y = (u - sign*v for u, v in zip(goal, start))
        test = {(sign*p+x, sign*q+y): m for (p, q), m in a.items()}
        if test == b:
            return True
    return False


def pair(v):
    out = Counter()
    for (a, b), (c, d) in product(v, repeat=2):
        out[a-c, b-d] += v[a, b]*v[c, d]
    return out


def equilateral(v):
    # Enumerate every stellar triple, collecting equal Fourier exponents
    # under the k, Rk, R^2 k geometry. No floating-point comparisons here.
    out = Counter()
    for (a, b), (c, d), (e, f) in product(v, repeat=3):
        out[a-d-e+f, b+c-d-e] += v[a, b]*v[c, d]*v[e, f]
    return out


def exact_witness(v):
    roots = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    real, imag = 0, 0
    for (a, b), (c, d), (e, f) in product(v, repeat=3):
        phase = -2*a + b + c - d + e
        r, i = roots[phase % 4]
        weight = v[a, b]*v[c, d]*v[e, f]
        real += weight*r
        imag += weight*i
    return real, imag


def signal(v, x, y):
    return sum(w*exp(1j*((a-b/2)*x - sqrt(3)*b*y/2))
               for (a, b), w in v.items()) / 36


def bispectrum(v, x, y, u, w):
    return signal(v, x, y) * signal(v, u, w) * signal(v, -u-x, -w-y)


def main():
    a, b = skies(1), skies(-1)
    assert not translated_equal(a, b, 1) and not translated_equal(a, b, -1)
    assert pair(a) == pair(b) and equilateral(a) == equilateral(b)
    assert sum(pair(a).values()) == 36**2 and sum(equilateral(a).values()) == 36**3
    print("Common Fourier coefficient counts", len(pair(a)), len(equilateral(a)))

    assert exact_witness(a)[0] == 1440
    assert exact_witness(b)[0] == 0
    print("Unequal triangle, numerators", exact_witness(a), exact_witness(b))
    gram = lambda h, k: h*h + k*k + h*k
    assert [gram(*s) for s in [(-2, 1), (1, -1), (1, 0)]] == [3, 1, 1]

    # Independent checks using physical positions rather than formal exponents.
    def dual(h, k):
        return pi*h/2, -pi*(2*k+h)/(2*sqrt(3))
    v1, v2 = dual(-2, 1), dual(1, -1)
    assert abs(bispectrum(a, *v1, *v2).real - 5/162) < 1e-14
    assert abs(bispectrum(b, *v1, *v2).real) < 1e-14
    for radius in [0.7, 1.5, 4.5, 11.0]:
        for j in range(101):
            x, y = radius*cos(2*pi*j/101), radius*sin(2*pi*j/101)
            r, s = -(x + sqrt(3)*y)/2, (sqrt(3)*x - y)/2
            assert abs(bispectrum(a, x, y, r, s) - bispectrum(b, x, y, r, s)) < 1e-13
    # Two long equal sides with one short side. This probes the special
    # case for which a unique-longest-side induction alone is insufficient.
    angle = 2.49
    u, w = 2*cos(angle), 2*sin(angle)
    assert (2+u)**2 + w**2 < 2**2
    gap = abs((bispectrum(a, 2, 0, u, w) - bispectrum(b, 2, 0, u, w)).real)
    assert gap > 1e-4
    print("Equal long sides, gap", gap)


if __name__ == "__main__":
    main()
