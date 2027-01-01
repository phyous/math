"""Sharp band displacements plus spin-dependent energy penalties. No downloads."""
from cmath import exp
from math import pi, cos, sin
from itertools import product

GAP = 1 / 4
INSIDE = 1 / 4
EDGE = 1 / 8
SPIN_ONE = (1, 2, 3)
PENALTY = 1 / 32


def close(a, b):
    return abs(a - b) < 2e-12


def levels(n, onsite, hop):
    # Direct periodic difference equation at all momenta.
    # Use a Rayleigh quotient, then test all rows independently.
    for k in range(n):
        z = exp(2j * pi * k / n)
        v = [z ** (-x) for x in range(n)]
        g = [
            onsite * v[x] + hop * (v[x-1] + v[(x+1) % n])
            for x in range(n)
        ]
        e = sum(a.conjugate()*b for a, b in zip(v,g)) / n
        assert abs(e.imag) < 1e-12 and all(close(a*e, b) for a,b in zip(v,g))
        yield e.real


def examples():
    for n in range(5, 61):
        first = list(levels(n, 1, 1 / 8))
        if n % 2:
            assert close(min(first)-.75, GAP*(1-cos(pi/n))), "odd gap displacement"
            below = max(levels(n, 1, -1 / 16))
            above = min(levels(n, 7 / 5, 1 / 16))
            assert close(1.125-below, EDGE*(1-cos(pi/n))), "internal lower endpoint"
            assert close(above-1.275, EDGE*(1-cos(pi/n))), "internal upper endpoint"
        if n % 4 == 2:
            assert close(min(abs(e-1) for e in first), INSIDE*sin(pi/n)), "midband miss"
    print("periodic sharpness, 56 sizes")

def tilt_and_spin():
    # Site vacancy, A singlet, B Cartesian triplet. In one-excitation
    # coordinates internal labels 0,1,2,3 correspond to A,Bx,By,Bz.
    tested = 0
    for n in (5, 7, 12, 39):
        for k,c in product(range(n), range(4)):
            p = 2*pi*k/n
            z = exp(1j*p)
            wave = [z**(-x) for x in range(n)]
            # Infinitesimal rotations in each coordinate plane, summed Casimir.
            e = tuple(int(j==c) for j in range(4))
            def rotate(a, i, j):
                w = [0]*4
                w[i],w[j] = -a[j],a[i]
                return w
            cas = [0]*4
            for i,j in ((1,2),(2,3),(3,1)):
                d = rotate(rotate(e,i,j),i,j)
                cas = [x-y for x,y in zip(cas,d)]
            spin = int(c in SPIN_ONE)
            assert cas == [spin*(spin+1)*x for x in e], "Casimir label"
            # Measured penalty is (U - U*)/(64 i).
            shift = wave[-1:]+wave[:-1]
            inv = wave[1:]+wave[:1]
            ell = 1.4 if spin else 1
            hop = (2*spin-1)/16
            predicted = ell + 2*hop*cos(p) + PENALTY*sin(p)
            for a,b,u in zip(shift,inv,wave):
                assert close(a,z*u), "relative momentum"
                target = ell*u+hop*(a+b)+(a-b)/(64j)
                assert close(target, predicted*u), "tilted spin band"
            tested += 1
    print("Casimir and sine penalty tests", tested)

def vacancy():
    # Unnormalized summed vacancy, 2,3,...,r removed sites at each end.
    # All 2^n occupation patterns and periodic shifts -4..4.
    tested = 0
    for n in (11,12,15):
        r=n//3
        def value(bits):
            return sum(not any(bits[:t]+bits[n-t:]) for t in range(2,r+1))
        for bits in product((0,1), repeat=n):
            a=value(bits)
            for j in range(-4,5):
                b=value(bits[-j:]+bits[:-j])
                assert (a-b)**2 <= j*j, "double shift commutator"
                tested += 1
    print("nested-layer shift transitions", tested)


if __name__ == "__main__":
    examples()
    tilt_and_spin()
    vacancy()
