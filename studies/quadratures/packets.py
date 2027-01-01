"""Pure packet test in one mode, separate from the interpolation checks.

Take equal translates of opposite momenta, with a central packet. Solve for
the exact target moments numerically using overlaps. Test the result by
integrating the wave function independently on the two axes and a diagonal.
"""

import cmath
import math


def packets(s, r):
    edge = math.sqrt(s / 2)
    return [(0, math.sqrt(1 - s)), (r, edge), (-r, edge)]


def moments(s, b, r):
    mass = pp = qq = 0
    for u, a in packets(s, r):
        for v, c in packets(s, r):
            w = a * c * math.exp(-((u - v) ** 2) / (8 * b))
            mass += w
            pp += w * (b + ((u + v) / 2) ** 2)
            qq += w * (1 / (4 * b) - (u - v) ** 2 / (16 * b * b))
    return mass, pp / mass, qq / mass


def correct(s):
    b, r = 1, math.sqrt(0.5 / s)
    initial = abs(moments(s, b, r)[1] - 1.5)
    for _ in range(12):
        mass, p, q = moments(s, b, r)
        if max(abs(p - 1.5), abs(q - 0.25)) < 2e-14:
            return initial, b, r, mass
        step = 1e-6
        _, p1, q1 = moments(s, b + step, r)
        _, p2, q2 = moments(s, b, r + step)
        dp, dq = 1.5 - p, 0.25 - q
        a, c = (p1 - p) / step, (p2 - p) / step
        d, e = (q1 - q) / step, (q2 - q) / step
        b += (e * dp - c * dq) / (a * e - c * d)
        r += (a * dq - d * dp) / (a * e - c * d)
    raise AssertionError("moment correction failed")


def measure(s, b, r, mass, cosine, sine):
    # x = Q cos(theta) + P sin(theta). The rotated centered Gaussian has
    # quadratic phase proportional to its position-momentum covariance.
    variance = cosine * cosine / (4 * b) + sine * sine * b
    covariance = sine * cosine * (b - 1 / (4 * b))
    curvature = complex(-0.25, covariance / 2) / variance
    norm = mass * math.sqrt(2 * math.pi * variance)
    step = 0.004
    stop = math.ceil((r + 12) / step)
    pieces = packets(s, r)

    def values(i):
        x = i * step
        amp = sum(
            a
            * cmath.exp(
                curvature * (x - sine * u) ** 2 + 1j * cosine * u * (x - sine * u / 2)
            )
            for u, a in pieces
        )
        density = abs(amp) ** 2 / norm
        weight = density * (1 if i == 0 else 2) * step
        return weight, weight * x * x, -weight * math.log(density) if density else 0

    total, second, ent = map(
        math.fsum, zip(*(values(i) for i in range(stop + 1)), strict=True)
    )
    assert abs(total - 1) < 1e-10
    return second, ent


def compact_windows(density, centers, step, halfspan):
    # Center variables first to preserve accuracy at large displacement.
    assert min(b-a for a,b in zip(centers,centers[1:])) > 2*step*halfspan
    def row(x):
        d = density(x)
        return d*step, d*step*x*x, -d*step*math.log(d) if d else 0
    m,q,h = map(math.fsum,zip(*(row(center+j*step)
             for center in centers for j in range(-halfspan,halfspan+1))))
    assert abs(m-1)<1e-11
    return q,h


def far_pair(s):
    _,b,r,mass = correct(s)
    c = math.sqrt(0.5)
    var = (b+1/(4*b))/2
    ent = 0
    for d in [c,-c]:
        curvature = complex(-0.25,c*d*(b-1/(4*b))/2)/var
        components = packets(s,r)
        def density(x):
            amp = sum(a*cmath.exp(curvature*(x-d*u)**2+1j*c*u*(x-d*u/2))
                      for u,a in components)
            return abs(amp)**2/(mass*math.sqrt(2*math.pi*var))
        # At these s the three windows are disjoint by many widths.
        q,h=compact_windows(density,[-r*c,0,r*c],0.004,3000)
        assert abs(q-0.875)<1e-10
        ent += h
    return ent


def square_packet(s):
    # Vacuum plus four coherent states at a quarter-turn orbit. Fourier
    # symmetry fixes equal variances, equal entropies and zero covariance.
    # At s>0, overlap terms are tiny and the moments are numerical targets.
    r = math.sqrt(0.5/s)
    def density(x):
        f = lambda x: math.exp(-x*x/2)
        amp = (math.sqrt(1-s)*f(x)
               + math.sqrt(s)/2*(f(x-r)+f(x+r)+2*math.cos(r*x)*f(x)))
        return amp*amp/math.sqrt(math.pi)
    q,h=compact_windows(density,[-r,0,r],0.002,5000)
    assert abs(q-0.75)<1e-10
    return 2*h


def scalar_check(factor):
    # Squeeze to equal marginal variances and rotate 45 degrees. In the
    # eigenbasis of V=diag(d,D), the diagonal x,y of any W<=V satisfies
    # x<=d, xy>=1/4+z². Thus y-x>=1/(4d)-d when d<=1/2. Back in the
    # lab basis the covariance has magnitude |x-y|/2 and the product
    # of variances is det W + (x-y)^2/4, independent of the squeeze.
    from fractions import Fraction as F
    n = 0
    for d in [F(1,8),F(1,4),F(49,100),F(1,2),F(51,100),F(3,4)]:
        for D in [max(d,1/(4*d)),max(F(3,2),1/(4*d)),F(5,1)]:
            for squeeze in [F(1),F(4),F(1,7)]:
                lower = 1+max(0,1/(4*d)-d)**2
                x = min(d,F(1,2))
                y = 1/(4*x)
                assert x<=d and y<=D and x*y==F(1,4)
                a,b,c = (x+y)*squeeze/2,(x+y)/(2*squeeze),(x-y)/2
                assert a*b-c*c==F(1,4)
                assert 4*a*b==lower
                value = d+1/(4*d) if d<F(1,2) else F(1)
                assert value**2==lower, "Gaussian optimum misses determinant floor"
                if d==F(1,4) and D==F(3,2):
                    assert F(str(factor))**2==lower, "reported factor differs from matrix minimum"
                n += 1
    print("exact scalar matrix minima",n)


if __name__ == "__main__":
    reported = 1.25
    optimum = math.log(reported * math.pi * math.e)
    previous = math.inf
    for s in [0.02, 0.01, 0.005, 0.002, 0.001]:
        initial, b, r, mass = correct(s)
        if s == 0.02:
            assert initial > 1e-3
        for c, d, target in [
            (1, 0, 0.25),
            (0, 1, 1.5),
            (math.sqrt(0.5), math.sqrt(0.5), 0.875),
        ]:
            second, h = measure(s, b, r, mass, c, d)
            assert abs(second - target) < 1e-10
        # The wave function is real and even on the momentum axis. The two
        # perpendicular diagonals therefore have equal entropy.
        gap = 2 * h - optimum
        print(
            f"s={s:.3f} uncorrected error {initial:.6g}  b={b:.9f}  r={r:.7f}  excess {gap:.9f} nats"
        )
        assert 0 < gap < previous
        previous = gap
    assert previous < 0.02

    for s in (1e-4,1e-6,1e-8,1e-10):
        excess = far_pair(s)-optimum
        print(f's={s:.0e} diagonal excess {excess:.11g}')
        assert 0<excess<previous, "claimed lower bound exceeded by a pure packet"
        previous = excess
    assert previous<6e-9, "rare packets approach a different floor"
    high = 1.0
    last=math.inf
    for s in [0.0005,0.0001,0.00002]:
        excess=square_packet(s)-math.log(high*math.pi*math.e)
        print(f's={s:.0e} square excess {excess:.11g}')
        assert 0<excess<last, "zero-correction branch exceeds a physical packet"
        last=excess
    assert last<0.0004
    scalar_check(reported)
