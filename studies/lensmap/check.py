"""Compact lens ambiguity. Rational delay histograms and direct diffraction."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import cos, fsum, pi, sin, sqrt, log, exp
from cmath import exp as cexp

D = 65536
P = (1, 2, 3)
LAMBDA = F(1, 256)
EPS = F(1, 32768)


def patches():
    for bits in product(range(2), repeat=len(P)):
        x = D*(1 + sum(e << j for j, e in enumerate(bits)))
        a = D*sum((e << j)*p for j, (e, p) in enumerate(zip(bits, P)))
        yield x, a, (-1)**sum(bits)


def cutoff_laplacian(a, b):
    z = b*b-a*a
    return 24*b*b/z**2 + F(15, 2)/z


def verify_lens():
    centers = list(patches())
    assert sorted(x for x, _, _ in centers) == [D*i for i in range(1, 9)]
    height = max(abs(a) for _, a, _ in centers)
    assert height == 17*D
    assert height * cutoff_laplacian(F(1, 8), F(1, 4))/D**2 < F(1, 4)
    assert (1 + 4*F(5, 2) + 2*cutoff_laplacian(1, 2))*LAMBDA < F(1, 4)
    assert 56*EPS < LAMBDA/2
    assert LAMBDA + 8*EPS < min(P)
    # The trace perturbations have disjoint transition regions.
    assert LAMBDA + 112*EPS < F(1, 4)
    # Check angular contribution from an annulus in log radius [0,2],
    # with constant quadrupole -cos(2 theta)/4. Direct log potential
    # integration tests the sign and factor against the harmonic series.
    for x, y in [(0.7, 0.17), (0.42, -.54), (-0.18, 0.5)]:
        terms = []
        for j in range(48):
            r = exp((j+.5)/24)
            for k in range(96):
                v = 2*pi*(k+.5)/96
                sep = sqrt((x-r*cos(v))**2 + (y-r*sin(v))**2)
                terms.append(-cos(2*v)*log(sep)*r*r/(2*96*24))
        assert abs(fsum(terms) - (x*x-y*y)/4) < 3e-13
    print("Analytic margins and annular quadrupole checked")


def local_samples(n):
    for i, j in product(range(-n, n+1), repeat=2):
        if i*i+j*j >= n*n:
            continue
        x, y = F(i, n), F(j, n)
        yield x, y, (LAMBDA*x*x + y*y)/2, EPS*(1-x*x-y*y)**4


def histogram(p, q, patches, samples, sign):
    out = Counter()
    for offset, height, parity in patches:
        for x, y, center, bump in samples:
            delay = height + center - p*(x+offset) - q*y + sign*parity*bump
            out[delay] += 1
    return out


def diffraction(hist, nu):
    # Reduce rational phases modulo one before calling floating trigonometry.
    a = [count*cexp(2j*pi*float((delay*nu) % 1))
         for delay, count in hist.items()]
    return complex(fsum(v.real for v in a), fsum(v.imag for v in a))


def independent(n):
    samples = list(local_samples(n))
    sites = list(patches())
    p, q, nu = F(1, 2), F(1, 5), F(11, 79)
    plus = histogram(p, q, sites, samples, 1)
    minus = histogram(p, q, sites, samples, -1)
    assert plus != minus
    direct = (diffraction(plus, nu) - diffraction(minus, nu)) / n**2
    # Separate calculation of one packet and the geometric factors.
    w = 2*pi*float(nu)
    val = sum(2j * sin(w*float(bump)) * cexp(1j*w*float(base - p*x - q*y))
              for x, y, base, bump in samples) / n**2
    val *= cexp(2j*pi*float((-nu*p*D) % 1))
    for i, slope in enumerate(P):
        val *= 1 - cexp(2j*pi*float((nu*D*2**i*(slope-p)) % 1))
    assert abs(direct-val) < 5e-14
    print(f"Off-track integral at grid {n}   {abs(direct):.11g}")
    return direct


def main():
    verify_lens()
    sites, samples = list(patches()), list(local_samples(7))
    for p, q in product(P, [F(-4), F(0), F(2, 3), F(5)]):
        plus = histogram(p, q, sites, samples, 1)
        minus = histogram(p, q, sites, samples, -1)
        assert plus == minus and sum(plus.values()) == len(samples)*8
        altered = sites[:-1] + [(sites[-1][0], sites[-1][1], -sites[-1][2])]
        assert histogram(p, q, altered, samples, 1) != minus
    print("All 12 exact histograms match. A single wrong sign breaks every match.")
    a, b = independent(10), independent(20)
    assert abs(a-b) < abs(b)*1e-4 and abs(b) > 1e-7


if __name__ == "__main__":
    main()
