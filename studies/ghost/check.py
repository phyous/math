"""Independently form the aperture, the nonlinear readings and the decoded peaks."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import erfc, exp, isqrt, log, pi, prod, sqrt

import numpy as np

SIX = (29, 31, 37, 41, 43, 47)


def primes(n):
    sieve = bytearray([1]) * (n + 1)
    for i in range(2, isqrt(n) + 1):
        if sieve[i]:
            for j in range(i * i, n + 1, i):
                sieve[j] = 0
    return [i for i in range(2, n + 1) if sieve[i]]


def subsets(src):
    return [s for k in range(2, len(src) + 1) for s in combinations(src, k)]


def character(p):
    idx = np.arange(1, (p + 1) // 2, dtype=np.int64)
    c = -np.ones(p, dtype=np.int64)
    c[0] = 0
    c[idx * idx % p] = 1
    assert c.sum() == 0
    return c


def exact_pixels(c, src):
    # Photon rates log(3) per open shadow. Numerators over 3^k.
    hits = sum(np.roll(c > 0, i).astype(np.int64) for i in src)
    return 3 ** len(src) - 3 ** (len(src) - hits)


def decode(c, counts):
    r = np.fft.irfft(np.fft.rfft(counts) * np.fft.rfft(c).conj(), n=c.size)
    assert abs(r - np.rint(r)).max() < 1e-4
    return np.rint(r).astype(np.int64)


def trace_test(p, src):
    # Compare integer cyclic correlation with separate curve point counts.
    c = character(p)
    k = len(src)
    signals = exact_pixels(c, src)
    scores = decode(c, signals)
    x = np.arange(p)
    a = {i: c[(x - i) % p] for i in src}
    delta = signals - (3**k - prod(2 - a[i] for i in src))
    assert np.count_nonzero(delta) == k
    traces = {}
    for S in subsets(src):
        poly = prod(a[i] for i in S)
        # #C(F_p) = p + sum chi + 1 + (even degree).
        traces[S] = -decode(c, poly) - (len(S) % 2)
    n = 0
    for u in range(p):
        if u in src:
            continue
        y = sum(int(c[(i - u) % p]) * int(delta[i]) for i in src) - k * 2 ** (k - 1)
        for S, t in traces.items():
            y += (-1) ** len(S) * 2 ** (k - len(S)) * (int(t[u]) + len(S) % 2)
            assert int(t[u]) ** 2 <= 4 * (len(S) // 2) ** 2 * p
        assert y == scores[u]
        assert y == np.dot(np.roll(c, u), signals)
        n += 1
    return n


def collisions(src):
    A = (0, *src)
    for i in src:
        pairs = {(u, v) for u, v in combinations(A, 2) if (u - v) % i == 0}
        assert pairs == {(0, i)} and i in primes(i)
    fam = subsets(src)
    for s, t in combinations(fam, 2):
        assert set(s) ^ set(t)
    return Counter(len(s) // 2 for s in fam)


def horizontal():
    m = collisions(SIX)
    assert m == {1: 35, 2: 21, 3: 1}
    var = sum(Fraction(1, 4 ** len(s)) for s in subsets(SIX))
    bound = sum(Fraction(2 * (len(s) // 2), 2 ** len(s)) for s in subsets(SIX))
    assert var == Fraction(5385, 4096) and bound == Fraction(547, 32)
    print("curve counts", m, "variance, endpoint", var, bound)
    obs = []
    anti = 0
    for p in primes(20000):
        if p <= max(SIX):
            continue
        c = character(p)
        q = np.dot(c, exact_pixels(c, SIX))
        obs.append(q / (64 * sqrt(p)))
        if p % 4 == 3:
            # Symmetric sources give an odd cubic at the central trial position.
            assert np.dot(c, np.roll(c, -1) * np.roll(c, 1)) == 0
            anti += 1
    print(
        "horizontal",
        len(obs),
        "mean, variance, largest",
        *(round(f, 6) for f in [np.mean(obs), np.var(obs), max(obs)]),
    )
    print("symmetric zero controls", anti)


def two(p):
    c = character(p)
    src = (0, 1)
    q = exact_pixels(c, src)
    # In units of A sqrt(p), absorb the numerator denominator into A.
    z = decode(c, q) / (4 * sqrt(p))
    peak = max(z[2:])
    assert abs(peak - 0.5) < 10 / sqrt(p)
    # For the shifted two-source field the uncorrected cubic trace has mean 0.
    tr = -decode(c, c * np.roll(c, 1))[2:]
    assert (tr * tr).sum() == p * p - 2 * p - 3
    print(
        "vertical",
        p,
        "peak, variance, source scores",
        round(peak, 7),
        round(z[2:].var(), 7),
        np.round(z[:2], 4),
    )
    return c, q, z


def extra_tests():
    # Covariance of neighboring artifacts. The inputs are deterministic.
    p = 524287
    c = character(p)
    z = decode(c, exact_pixels(c, (0, 1, 2))) / (8 * sqrt(p))
    cov = np.cov(z[3:-1], z[4:], ddof=0)[0, 1]
    assert abs(cov - 1 / 16) < 0.002
    print("three-source neighboring covariance", round(cov, 7))
    # Weak target at the most unfavorable site. No frame noise.
    q = exact_pixels(c, (0, 1))
    idx = np.arange(2, p)
    a = int(idx[decode(c, q)[idx].argmin()])
    keep = idx[idx != a]
    for beta in (1.8, 2.2):
        transmit = np.roll(c > 0, a)
        mean = 1 - (1 - q / 9) * np.where(transmit, exp(-beta / sqrt(p)), 1.0)
        scores = np.fft.irfft(np.fft.rfft(mean) * np.fft.rfft(c).conj(), n=p) * 9 / (4 * sqrt(p))
        gap = scores[a] - scores[keep].max()
        print("target, rate coefficient, margin", a, beta, round(gap, 7))
        assert abs(gap - (beta / 2 - 1)) < 0.012


def peak_test():
    p = 8191
    c, q, z = two(p)
    gen = np.random.default_rng(90210)
    # Use exact diagonal variance for a finite independent Gaussian diagnostic.
    v = q * (9 - q)
    std = np.sqrt((v.sum() - v[2:]) / (16 * p))
    for F in (1, 32, 256):
        draws = []
        for _ in range(32):
            ns = gen.binomial(F, q / 9, size=(32, p))
            scores = decode(c, ns) * 9 / (4 * F * sqrt(p))
            draws.extend(scores[:, 2:].max(axis=1))
        lo, hi = 0.0, 12.0
        for _ in range(31):
            mid = (lo + hi) / 2
            norm = (mid - z[2:]) * sqrt(F / 2) / std
            lcdf = sum(log(0.5 * erfc(-d)) for d in norm)
            if lcdf < -log(2):
                lo = mid
            else:
                hi = mid
        w = sqrt(16 * F / 11)
        u = sqrt(
            2 * log(p) - 2.5 * log(2 * log(p)) + 2 * log(4 / sqrt(pi)) - 3 * log(w) - log(2 * pi)
        )
        asym = 0.5 + (u - log(log(2)) / u) / w
        print(
            "frames, simulated median, independent normal median, limit centering",
            F,
            *(round(f, 6) for f in [np.median(draws), mid, asym]),
        )
        assert abs(np.median(draws) - mid) < 0.15 / sqrt(F)


if __name__ == "__main__":
    tests = sum(trace_test(p, SIX) for p in (53, 113, 197, 401, 1009))
    print("exact score comparisons", tests)
    horizontal()
    for p in (65537, 131071, 524287):
        two(p)
    extra_tests()
    peak_test()
