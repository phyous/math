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


if __name__ == "__main__":
    optimum = math.log(1.25 * math.pi * math.e)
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
