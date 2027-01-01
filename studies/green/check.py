"""Independent radial comparisons in dimension three. Standard library.

q is minus the sectional curvature. The observation is made in the
q=1 reference metric. Includes examples where the true space is closed.
"""

from itertools import pairwise
from math import cos, cosh, exp, isclose, pi, sin, sinh, sqrt

lam = 2.0
ref = 1.0


def radial(q, r):
    k = sqrt(abs(q))
    if not q:
        return r, 1.0
    if q < 0:
        return sin(k * r) / k, cos(k * r)
    return sinh(k * r) / k, cosh(k * r)


def vol(q, r):
    s, c = radial(q, r)
    return 4 * pi * ((s * c - r) / (2 * q) if q else r**3 / 3)


def kernel(q, r):
    # Return value, outward tail flux and weighted volume.
    a = sqrt(lam + q)
    s, c = radial(q, r)
    if q < 0:
        end = pi / sqrt(-q)
        denom = sinh(a * end)
        if r >= end:
            return a / (4 * pi * denom), 0.0, None
        u = sinh(a * (end - r)) / denom
        du = -a * cosh(a * (end - r)) / denom
        w = None
    else:
        u = exp(-a * r)
        du = -a * u
        w = 4 * pi * (s * cosh(a * r) - c * sinh(a * r) / a) / lam
    return u / (4 * pi * s), c * u - s * du, w


def invert(target, q):
    high = pi / sqrt(-q) if q < 0 else 32.0
    if kernel(q, high)[0] >= target:
        return high
    low = 0.0
    for _ in range(80):
        y = (low + high) / 2
        if kernel(q, y)[0] > target:
            low = y
        else:
            high = y
    return (low + high) / 2


def compare(q, R):
    u, f0, w0 = kernel(ref, R)
    r = invert(u, q)
    g, f, w = kernel(q, r)
    assert r >= R - 1e-11 or not f
    assert g >= u * (1 - 1e-10)
    d = 1 - f / f0
    gap = vol(ref, R) - vol(q, R)
    if q < 0 and not f:
        gap = vol(ref, R) - vol(q, min(R, pi / sqrt(-q)))
    rhs = d * (vol(ref, R) + f0 / (lam * u))
    assert -1e-10 <= gap <= rhs + 1e-8 and 0 < d <= 1
    if d < 1 - f0:
        low = 0.0
        high = R
        for _ in range(70):
            mid = (low + high) / 2
            if kernel(ref, mid)[1] > f0 / (1 - d):
                low = mid
            else:
                high = mid
        clip = vol(ref, R) - (1 - d) * vol(ref, low)
        assert gap <= clip + 1e-7 and clip <= rhs + 1e-7
    if w is not None:
        assert w > w0
        # Flux of the eigenfunction-weighted Green identity.
        s, _ = radial(q, r)
        a = sqrt(lam + q)
        assert isclose(lam * g * w + f * sinh(a * r) / (a * s), 1.0, abs_tol=1e-11)
    return d, gap, rhs, None if w is None else w - w0


def slope(q, R):
    # d/dR of normalized shortfall via moving level sets.
    u, f0, _ = kernel(ref, R)
    r = invert(u, q)
    s = radial(q, r)[0]
    f = kernel(q, r)[1]
    if not f:
        return 0.0
    v = (f / f0) * (radial(ref, R)[0] / s) ** 2
    assert 0 < v < 1
    return lam * u / f0 * 4 * pi * s * s * (1 - v * v) / v


def run():
    grid = [0.25 * j for j in range(1, 21)]
    for q in (-1.5, -1.0, -0.25, 0.0, 0.2, 0.7, 0.98):
        obs = [compare(q, R) for R in grid]
        assert all(a[0] <= b[0] + 1e-12 for a, b in pairwise(obs))
        for R in grid:
            h = 0.00001
            diff = (compare(q, R + h)[0] - compare(q, R - h)[0]) / (2 * h)
            assert isclose(diff, slope(q, R), abs_tol=2e-8, rel_tol=1e-6)
        print("q", q, "tail shortfall", *(round(a[0], 6) for a in obs[1:12:2]))
    assert compare(-1.0, 5.0)[0] == 1.0
    ratios = []
    for i in (2, 3, 4, 5, 6):
        delta, gap, rhs, excess = compare(ref - 10 ** (-i), 1.0)
        ratios.append([delta / gap, excess / gap, rhs / gap])
        print("step", 10 ** (-i), "gaps divided by volume loss", *ratios[-1])
    for v, u in zip(*ratios[-2:]):
        assert v > 0 and isclose(v, u, rel_tol=3e-5)
    # Flat two-dimensional heat-time integral.
    n = 20000
    beta = sum(1 / (1 - t * (1 - t)) for t in ((j + 0.5) / n for j in range(n))) / n
    assert abs(beta - 2 * pi / (3 * sqrt(3))) < 1e-9
    print("flat strip endpoint ratio", beta)


if __name__ == "__main__":
    run()
