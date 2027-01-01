"""Tests of the sequential adversary and tip schedule. Standard Python."""

from fractions import Fraction as F
from math import asin, pi, sin
from random import Random


def adversary(k, turns):
    # The test covers the geometry of (23), assuming the stated smooth
    # derivative bounds. The queries know the current center, an advantage
    # the actual sampler need not have. All coordinates are dyadic.
    rng = Random(526 + k)
    probes = []
    tilt = F(0)
    exponent = 6
    for turn in range(turns):
        r = F(1, 1 << exponent)
        shift = F(1, 2**32) * r ** (k - 1)
        mode = turn % 5
        s = (
            tilt,
            tilt + shift,
            tilt - shift,
            tilt + F(rng.randint(-7, 7), 4) * r**3,
            F(0),
        )[mode]
        v = F(0) if mode < 3 else F(rng.randint(-3, 3), 4) * r
        probes.append((s, v))
        new_tilt = tilt + (shift if s <= tilt else -shift)
        b = ((k - 1) * exponent + 32 + 6 + 2) // 3
        next_r = F(1, 1 << b)
        assert 2 * next_r < r
        assert shift + 4 * next_r**3 < 4 * r**3
        assert 8 * next_r**3 < shift
        assert all(
            abs(u - new_tilt) > 4 * next_r**3 or abs(w) > next_r for u, w in probes
        )
        tilt, exponent = new_tilt, b
    print("smoothness", k, "turns", turns, "final -log2 r", exponent)


def schedule(d, m, k, noise=0.0):
    # A disk of radius d. Bound the right hand side of (27)
    # by integrating elementary majorants, and independently evaluate
    # the integrand by midpoint samples. x is the angle to the nearer tip in [0,pi/2].
    scale = max(d / m, noise)
    lo = max(noise, scale * (scale / d) ** 0.25)

    def step(x):
        return max(lo, scale * (2 * sin(x / 2)) ** 0.2)

    # Arclength steps at one third the current radius.
    x = 0
    n = 0
    while x < pi / 2:
        h = step(x)
        y = min(pi / 2, x + h / (3 * d))
        assert abs(step(y) - h) <= d * (y - x) * 0.20001 + 1e-15
        x = y
        n += 1
    assert n < 20 * m
    # Locate the switch from the floor by its analytic value.
    ratio = (lo / scale) ** 5 / 2
    transition = pi / 2 if ratio >= 1 else min(pi / 2, 2 * asin(ratio))
    assert abs(step(transition) - lo) < 1e-12 * scale
    # Verify the adaptive integrand and the elementary upper bound on
    # each piece, taking the singular tip into account.
    j = 16384
    dx = (pi / 2) / j
    q = 0.0
    for i in range(j):
        x = dx * (i + 0.5)
        width = 2 * d * sin(x)
        h = step(x)
        integrand = h ** (k - 1) / max(h, width)
        if x <= transition:
            bound = lo ** (k - 2)
        else:
            bound = scale ** (k - 1) * x ** ((k - 1) / 5 - 1) / d
        assert integrand <= bound * (1 + 1e-12)
        q += dx * integrand
    exponent = (k - 1) / 5
    cap = (
        transition * lo ** (k - 2)
        + scale ** (k - 1)
        / d
        * ((pi / 2) ** exponent - transition**exponent)
        / exponent
    )
    assert q <= 1.001 * cap
    assert cap < 10 * (m ** (1 - k) + noise ** (k - 2))
    return n, q


if __name__ == "__main__":
    for k in (5, 6, 7):
        adversary(k, 10)
    count = 0
    for k in (5, 6, 7, 9):
        for d in (0.001, 0.0625, 0.125):
            for m in (16, 64, 256, 1024, 4096):
                for noise in (0.0, d / m / 3, d / m, d / 4):
                    n, q = schedule(d, m, k, noise)
                    count += 1
                    if d == 0.125 and noise == 0 and k == 5:
                        print(
                            "budget",
                            m,
                            "quarter arc disks",
                            n,
                            "scaled integral",
                            q * m**4,
                        )
    print("schedule checks", count)
