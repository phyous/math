"""Derivative tests for the smoothed winding, and the staggered array test."""

from math import cos, exp, fsum, pi, sin, sqrt
from random import Random


def ternary(m):
    while m:
        b = (m + 1) % 3 - 1
        yield b
        m = (m - b) // 3


# Midpoint rule for a nonnegative even C-infinity mollifier.
N = 160
kernel = [((j + 0.5) / N - 1) for j in range(2 * N)]
weights = [exp(-1 / (1 - x * x)) for x in kernel]
nodes = [(u / 10000, w / fsum(weights)) for u, w in zip(kernel, weights, strict=True)]


def smooth(u):
    # Returns J'(u), J(u)-uJ'(u) in the units of (8).
    if u < 0.0999:
        return -1 / 3, 0
    if u > 0.1801:
        return 1.0, 0
    sl = []
    inter = []
    for off, w in nodes:
        r = u + off
        if r < 0.10:
            a, b = -1 / 3, 0
        elif r < 0.125:
            a, b = -11 / 3, 1 / 3
        elif r < 0.18:
            a, b = 61 / 11, -9 / 11
        else:
            a, b = 1, 0
        sl.append(w * a)
        inter.append(w * (b + off * a))
    return fsum(sl), fsum(inter)


def sheets(m, tau, dist, parity=1):
    # At the left of a corner, T(h)=0 for even h and 2/3 for odd h,
    # choosing v(s)+v(1-s)=4/3. Use the full digit sum of each sheet.
    lam = min(tau, 1 - tau)
    dl = 1 if tau < 0.5 else -1
    val = (1 - parity) / 3
    j0, inter0 = smooth(dist / lam)
    dx = val + parity * (dist * j0 + lam * inter0 + tau * dl * inter0)
    dy = -parity * tau * j0
    for i, b in enumerate(ternary(m)):
        j, inter = smooth(3**i * dist / lam)
        dx += parity * b * dl * inter
        dy -= parity * b * 3**i * j
    return dx, dy


def collisions():
    count = 0
    smallest = 1000
    for d in (1, 3, 7, 12, 18, 24):
        P = 3**d
        # First and second pairs force a carry at every lower digit.
        # The third pair crosses the sign change. The last is a long gap.
        for low, high in [
            ((P - 1) // 2, (P + 1) // 2),
            (-(P + 1) // 2, -(P - 1) // 2),
            (-1, 0),
            (-P - 1, P + 2),
        ]:
            for tau in (0.17, 0.33, 0.65, 0.87):
                for parity in (-1, 1):
                    for v in (0.10, 0.125, 0.18):
                        for i in range(-10, 11):
                            dist = min(tau, 1 - tau) * (v + i / 100000) / P
                            x, y = sheets(low, tau, dist, parity)
                            X, Y = sheets(high, tau, dist, parity)
                            gap = max(abs(X - x), abs(Y - y))
                            assert abs(x) <= 4 and abs(X) <= 4
                            assert gap > 1 / 25
                            smallest = min(smallest, gap)
                            count += 1
    print("Smoothed sheet comparisons", count, "minimum gap", smallest)


def alternative():
    """Exact lattice tests, plus shifts near tube boundaries at several scales."""
    rng = Random(119)
    tests = 0
    for K in (11, 16, 29):
        labels = [(k, m) for k in range(-4 * K, 4 * K + 1) if k for m in (-1, 0, 1)]
        # Subtract common x term in one transverse coordinate and scale by 32K.
        offsets = [16 * K * m - k for k, m in labels]
        assert len(set(offsets)) == len(offsets)
        for n in (2, 5, 12):
            a = 1 / K
            delta = a * a / (10**5 * n)
            r = delta * a / 1000
            M = 5 * sqrt(n)
            for k in (1, K - 1, 2 * K, 4 * K - 1):
                assert sin(pi * k * a / 16) >= k * a / 8
                for i in range(-20, 20):
                    for fraction in (-0.5, 0, 0.5):
                        # Anchor x locally, so a sub-picometer mesh is resolved.
                        xdist = 1.6 * r * fraction
                        ydist = []
                        for _ in range(n - 1):
                            angle = rng.choice((-1, 1)) * 4 * M * delta / (pi * k * a)
                            assert abs(cos(pi / 2 + angle)) <= abs(angle) + 3e-16
                            ydist.append(angle * delta / (2 * pi) - xdist * delta / 16)
                        spatial = sqrt(xdist**2 + sum(h * h for h in ydist))
                        assert spatial + r / 20 < r
                        tests += 1
    return tests


if __name__ == "__main__":
    collisions()
    print("Staggered centers", alternative())
