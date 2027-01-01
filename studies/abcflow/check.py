"""Exact periodic Fourier, polarization, frame and polynomial probes.
Run with Python 3.10 or later. No external data or packages.
"""

from fractions import Fraction as F
from itertools import product
from collections import Counter

ZERO = (0, 0, 0)
q = (1, 2, -1)
p = (-2, 1, 1)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def mul(s, a):
    return tuple(s * x for x in a)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return tuple(a[i - 2] * b[i - 1] - a[i - 1] * b[i - 2] for i in range(3))


def transverse(k, v):
    return add(v, mul(-F(dot(k, v), dot(k, k)), k))


def abc(A, B, C, N):
    # Amplitudes are scaled by 2 for the ABC wave and 8 for the envelope.
    # The resulting real/imaginary integer pair below is 16 times the
    # actual launch coefficient after applying curl at the shifted mode.
    carrier = [
        ((1, 0, 0), (0, 0, B), (0, -B, 0)),
        ((0, 1, 0), (C, 0, 0), (0, 0, -C)),
        ((0, 0, 1), (0, A, 0), (-A, 0, 0)),
    ]
    env = {ZERO: 8, q: 2, mul(-1, q): 2, p: 1, mul(-1, p): 1}
    launch = {}
    for n, re, im in carrier:
        assert cross(n, re) == im and cross(n, im) == mul(-1, re)
        for s in [-1, 1]:
            for j, d in env.items():
                k = add(mul(s * N, n), j)
                x = mul(-s * d, cross(k, im))
                y = mul(d, cross(k, re))
                assert dot(k, x) == dot(k, y) == 0
                assert k not in launch
                launch[k] = (x, y)
    env2 = Counter()
    for j, r in env.items():
        for h, s in env.items():
            env2[add(j, h)] += r * s
    largest = F(0)
    for k, w in env2.items():
        if k == ZERO:
            continue
        # Projected divergence integrated against the two heat input
        # factors with the output diffusion factor divided out.
        re = im = ZERO
        for l, (a, b) in launch.items():
            h = add(k, mul(-1, l))
            if h not in launch:
                continue
            c, d = launch[h]
            denominator = dot(l, l) + dot(h, h) - dot(k, k)
            assert denominator > 0
            t = F(1, 256 * denominator)
            re = add(re, mul(t, add(mul(dot(k, c), b), mul(dot(k, d), a))))
            im = add(im, mul(t, add(mul(dot(k, d), b), mul(-dot(k, c), a))))
        re, im = transverse(k, re), transverse(k, im)
        pred = mul(F(w, 256), transverse(k, (B * B * k[0], C * C * k[1], A * A * k[2])))
        largest = max(largest, *map(abs, re), *map(abs, add(im, mul(-1, pred))))
        if k == q:
            observed = im[1], pred[1]
    return observed, largest


def transfer():
    print("N,balanced,unequal squares,max balanced error,max unequal error")
    for N in [10, 20, 40, 80, 160, 320, 640, 1280]:
        (b, z), d = abc(1, 1, 1, N)
        (u, y), e = abc(2, 1, 3, N)
        assert z == 0 and y == F(13, 24)
        print(f"{N},{float(b):.11f},{float(u):.11f},{float(d):.11f},{float(e):.11f}")
        assert abs(b) < F(3, 10 * N * N) and abs(u - y) < F(5, 4 * N * N)
        assert d < F(3, 10 * N * N) and e < F(11, 10 * N)


def frame():
    peak = F(0)
    count = 0
    for a, b, c, x, y, z in product((-1, 1), repeat=6):
        S = ((a, x, y), (x, b, z), (y, z, c))
        made = [[F(0) for _ in range(3)] for _ in range(3)]
        for i in range(3):
            for r, s in product((-1, 1), repeat=2):
                v = (1, r, s)
                d = tuple(t * (1 + (i == j)) for j, t in enumerate(v))
                amp = (
                    2 * S[i][i]
                    - F(a + b + c, 3)
                    + F(6, 5) * (r * x + s * y + r * s * z)
                )
                peak = max(peak, abs(amp))
                assert amp + 6 > 0
                for h, j in product(range(3), repeat=2):
                    made[h][j] += (amp + 6) * d[h] * d[j] / 6
        for h, j in product(range(3), repeat=2):
            assert made[h][j] == 4 * S[h][j] + 24 * (h == j)
        count += 1
    assert peak == F(89, 15)
    print("positive frame at vertices", count, "largest coefficient", peak)


def roots():
    trials = 0
    min_g2 = F(1)
    max_s2 = F(0)
    for j in range(51):
        eigen = (F(0), F(j, 50), F(1))
        for i in range(3):
            d = tuple(1 + (i == k) for k in range(3))
            assert dot(d, d) == 6
            lo, hi = eigen[:2] if 2 * j >= 50 else eigen[1:]
            # The test uses finite rational approximants. The full bound
            # for the exact roots is analytic.
            for _ in range(60):
                x = (lo + hi) / 2
                v = tuple(a / (b - x) for a, b in zip(d, eigen))
                if dot(v, d) < 0:
                    lo = x
                else:
                    hi = x
            Ev = tuple(a * b for a, b in zip(eigen, v))
            u = transverse(v, Ev)
            g2 = dot(u, u) / dot(v, v)
            s2 = 1 - dot(u, d) ** 2 / (6 * dot(u, u))
            assert g2 >= F(5, 144) and 0 <= s2 < F(1, 10**30)
            trials += 1
            min_g2 = min(min_g2, g2)
            max_s2 = max(max_s2, s2)
    print(
        "polarization probes",
        trials,
        "min gamma squared",
        float(min_g2),
        "max angular sin squared",
        float(max_s2),
    )


def indices():
    cases = 0
    for n in range(1, 513):
        for inv in (1, 2, 8, 17, 127):
            stage = 0
            visits = 0
            active = set(range((n + inv - 1) // inv, n + 1))
            while active:
                assert min(active) >= n // (inv * 2**stage)
                assert max(active) <= (n + 2**stage - 1) // 2**stage
                if 1 in active:
                    assert n < 2 * inv * 2**stage
                    visits += 1
                parents = Counter()
                for m in active - {1}:
                    l = m // 2
                    r = m - l
                    assert (4 * l - 1) + (4 * r - 1) + 1 == 4 * m - 1
                    parents.update({l, r})
                assert max(parents.values(), default=0) <= 3
                active = set(parents)
                stage += 1
            assert visits <= 3 + (inv - 1).bit_length()
            cases += 1
    print("index schedules", cases)


if __name__ == "__main__":
    transfer()
    frame()
    roots()
    indices()
