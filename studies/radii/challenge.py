# /// script
# requires-python = ">=3.12"
# dependencies = ["scipy==1.18.1"]
# ///
"""Independent stellar mass/radius replay using enthalpy rather than radius.
Numerical tests only. No use of the Taylor series or ball arithmetic.
"""

from math import expm1, sqrt, tanh

from scipy.integrate import solve_ivp
from scipy.optimize import brentq, minimize_scalar


def star(hc, slope, start=1e-8):
    # rho = 1 + slope p. z is the enthalpy drop from the center.
    # s = 4 pi r^2. C = m/r. The surface is z=hc.
    def pressure(h):
        return expm1((1 + slope) * h) / (1 + slope)

    def rhs(z, state):
        s, c = state
        p = pressure(hc - z)
        dh = (1 - 2 * c) / (c + s * p)
        return (2 * s * dh, ((1 + slope * p) * s - c) * dh)

    pc = pressure(hc)
    mean = (1 + slope * pc) / 3
    s0 = 2 * start / (mean + pc)
    out = solve_ivp(
        rhs, (start, hc), (s0, s0 * mean), rtol=3e-12, atol=5e-15, method="DOP853"
    )
    assert out.success
    s, c = out.y[:, -1]
    return sqrt(s) * c, c


def curve(slope, start):
    def point(h):
        return star(h, slope, start)

    def mass(h):
        return point(h)[0]

    peak = minimize_scalar(
        lambda h: -mass(h),
        bounds=(0.03, 1.35 / sqrt(slope)),
        method="bounded",
        options={"xatol": 2e-11},
    )
    assert peak.success and 0.03 < peak.x < 1.35 / sqrt(slope)
    h0 = peak.x
    # Verify a change from rising to falling in this sample.
    assert mass(h0 - 0.0001) < mass(h0) > mass(h0 + 0.0001)
    if slope == 1:
        assert abs(tanh(h0) - 0.669868649) < 1e-6
    ratios = []
    for frac in (0.25, 0.5, 0.70, 0.90, 0.95, 1.0):
        h = brentq(lambda h, portion=frac: mass(h) - portion * mass(h0), 0.0001, h0)
        ratios.append(1 / point(h)[1])
    return ratios


if __name__ == "__main__":
    targets = (7.986, 4.9691, 3.9120, 3.21532, 3.05673, 2.82452)
    radii = (0.001, 0.0001, 0.0001, 0.00002, 0.00002, 0.00001)
    ref = curve(1.0, 1e-8)
    for slope in (1.0, 1.1, 2.0, 4.0, 8.0):
        other = curve(slope, 1e-7)
        if slope == 1:
            assert max(abs(x - y) for x, y in zip(other, ref)) < 1e-6
            assert all(abs(x - y) < r for x, y, r in zip(ref, targets, radii))
        else:
            assert all(x > y for x, y in zip(other, ref))
        print("density slope", slope, "R/M", *[round(v, 7) for v in other])
