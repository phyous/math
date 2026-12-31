# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy>=2,<3"]
# ///
"""Exact local and renewal tests, followed by two separate numerical paths."""

from itertools import pairwise, product
from math import erf, exp, pi, sqrt

import numpy as np

rho = (6 - 2 * sqrt(2)) / 7


def gap_step(g):
    v = np.minimum(2, np.where(g > 0, g, np.roll(g, -1)))
    return (g + np.roll(v, -1)) - v


def road_step(a):
    # Direct binary site update. At each 10 boundary the last
    # one or two cars move together into the first one or two spaces.
    b = a & ~np.roll(a, -1)
    b1 = b & np.roll(a, -2)
    b2 = b & ~b1
    m1 = b1 | (np.roll(b1, -1) & a)
    m2 = b2 | (np.roll(b2, -1) & a)
    result = (a & ~(m1 | m2)) | np.roll(m1, 1) | np.roll(m2, 2)
    return result, int(m1.sum() + 2 * m2.sum())


def finite():
    count = 0
    for n in range(1, 14):
        for word in product((0, 1), repeat=n):
            if not any(word):
                continue
            xs = [i for i in range(n) if word[i]]
            m = len(xs)
            g = [(xs[(i + 1) % m] - xs[i] - 1) % n for i in range(m)]
            v = [min(2, a or g[(i + 1) % m]) for i, a in enumerate(g)]
            h = [g[i] + v[(i + 1) % m] - v[i] for i in range(m)]
            for i in range(m):
                if h[i] == h[(i + 1) % m] == 0:
                    assert g[(i + 2) % m] == g[(i + 3) % m] == 0
                if (h[i] > 0) != (g[i] > 0):
                    assert g[(i + 1) % m] == 0 and (g[i] == 0 or g[(i + 2) % m] == 0)
            # Independently move rightmost pairs of cars at each boundary.
            moved = 0
            dest = list(word)
            for i, a in enumerate(word):
                if a and not word[(i + 1) % n]:
                    k = 1 + word[i - 1]
                    d = 2 - word[(i + 2) % n]
                    moved += k * d
                    for t in range(k):
                        dest[i - t] -= 1
                        dest[(i - t + d) % n] += 1
            assert moved == sum(v)
            assert sorted((x + s) % n for x, s in zip(xs, v)) == [
                i for i, a in enumerate(dest) if a == 1
            ]
            count += 1
    print("nonempty binary rings", count)


def support(g):
    for _ in range(len(g)):
        if not np.any((g == 0) & (np.roll(g, -1) == 0)):
            return g > 0
        g = gap_step(g)
    raise AssertionError("positive-drift ring failed to stabilize")


def first_passages(rng, n):
    # Unconditioned walk stopped on its first visit to level n.
    # Reverse each block jointly by reversing the entire finite list.
    size = round(1.25 * n / (1 - 2 * rho))
    parts = []
    peak = 0
    while peak < n:
        g = rng.geometric(rho, size) - 1
        parts.append(g)
        total = np.concatenate(parts)
        s = np.cumsum(np.where(total > 0, 1, -1))
        peak = int(s.max())
    a = np.flatnonzero(s == np.maximum.accumulate(s))
    a = a[s[a] > 0]
    starts = np.r_[0, a[np.r_[True, s[a[1:]] != s[a[:-1]]]][:n] + 1]
    assert len(starts) == n + 1
    return total[: starts[-1]][::-1], starts[-1] - starts[::-1]


def amplitude():
    rng = np.random.default_rng(771901)
    g, bounds = first_passages(rng, 60000)
    lengths = np.diff(bounds)
    assert np.all(lengths % 2 == 1)
    full = support(g)
    assert np.all(full[bounds[:-1]])
    # Compare blocks in isolation with the supports on the full ring.
    for x, y in pairwise(bounds[:1001]):
        assert np.array_equal(full[x:y], support(g[x:y]))
    k = np.add.reduceat(full.astype(np.int64), bounds[:-1])
    y = 2 * k - np.add.reduceat(g, bounds[:-1])
    sigma = sqrt((y * y).mean() / k.mean())
    amp = rho * sigma / sqrt(2 * pi)
    print(
        f"first-passage blocks {len(k)}, mean length {lengths.mean():.4f}, mean reward {y.mean():.4f}"
    )
    print(f"estimated sigma {sigma:.5f}, predicted current coefficient {amp:.5f}")
    assert abs(y.mean()) < 5 * float(y.std()) / sqrt(len(y))
    return sigma


def roads(coef):
    rng = np.random.default_rng(1876)
    samples = []
    times = (64, 128, 256, 512)
    for _ in range(20):
        road = rng.random(1 << 15) < rho
        cars = int(road.sum())
        row = []
        for t in range(1 + max(times)):
            road, current = road_step(road)
            if t in times:
                assert road.sum() == cars
                row.append((2 * cars - current) * sqrt(t) / len(road))
        samples.append(row)
    estimates = np.mean(samples, axis=0)
    errors = np.std(samples, axis=0, ddof=1) / sqrt(len(samples))
    for t, v, s in zip(times, estimates, errors):
        print(f"binary road, step {t:3}, scaled deficit {v:.5f} (between-road SE {s:.5f})")
    assert abs(estimates[-1] - coef) < 0.18 * coef + 4 * errors[-1]


def window(sigma):
    rng = np.random.default_rng(78206)
    n = 384
    for shift in (-0.25, 0.25):
        u = (9 * sqrt(2) - 8) * shift
        z = u / sigma
        phi = exp(-z * z / 2) / sqrt(2 * pi)
        cdf = (1 + erf(z / sqrt(2))) / 2
        predicted = rho * (sigma * phi + u * cdf)
        obs = []
        for _ in range(20):
            road = rng.random(1 << 14) < rho + shift / sqrt(n)
            cars = int(road.sum())
            for _ in range(n + 1):
                road, current = road_step(road)
            obs.append(sqrt(n) * (2 * cars - current) / len(road))
        se = np.std(obs, ddof=1) / sqrt(len(obs))
        print(
            f"window shift {shift:+}, predicted limit {predicted:.5f}, step {n} value {np.mean(obs):.5f} (SE {se:.5f})"
        )
        assert abs(np.mean(obs) - predicted) < 0.05 + 4 * se


if __name__ == "__main__":
    finite()
    sigma = amplitude()
    roads(rho * sigma / sqrt(2 * pi))
    window(sigma)
