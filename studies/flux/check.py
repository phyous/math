"""Check the finite cost margins and the differentiated split energies.
Run with python3 check.py, standard library only.
"""

from fractions import Fraction as F
from itertools import product
from math import log, log1p
from random import Random


A, B, K = F(7, 16), F(882, 100000), F(369, 10000)


def log_small(q, n=22):
    """Positive series, bounded by a geometric tail from the first omitted term."""
    assert 1 <= q <= 2
    x = (q - 1) / (q + 1)
    b = sum(2 * x ** (2 * i + 1) / (2 * i + 1) for i in range(n))
    return b, b + 2 * x ** (2 * n + 1) / ((2 * n + 1) * (1 - x * x))


def log_bounds(q):
    assert q >= 1
    p = 0
    while q >= 2:
        q /= 2
        p += 1
    two = log_small(F(2))
    return tuple(u + p * v for u, v in zip(log_small(q), two))


def h_bounds(x):
    return tuple(
        (B / A) ** 2 * (1 / (4 * x * x) + 1 / (3 * x) - s / 9)
        for s in reversed(log_bounds(1 + 3 / x))
    )


def j_bounds(x):
    return tuple(
        24 * K / (A * B) * (s / 32 + 1 / (12 * (1 + 3 * x)))
        for s in log_bounds((x + 3) / (x + F(1, 3)))
    )


def constants():
    p = F(3141, 1000)  # lower bound on pi
    assert 9 / (15 * p) <= A**2
    assert 16 / (27 * p**4) * 27 / (256 * p) <= F(1, 4) ** 6
    assert 1 / (64**2 * p) <= B**2
    assert F(4, 7) ** 4 < F(5, 9) ** 3
    # (8), including monotonicity of the polynomial in q² through q²=16.
    assert 2 * F(16, 2376) < F(1, 36)
    lo = F(6, 105) * (1 - F(16, 36) + F(16**2, 2376) - F(16**3, 247104))
    assert lo >= K
    margin = F(2, 15) - 16 * K / 6
    assert margin > 0 and margin**2 > F(313, 512**2)
    # h, j both decrease. Use opposite sides for subtraction.
    u, v, w = (F(i, 10000) for i in (102, 101, 72))
    assert h_bounds(u)[1] < 1 < h_bounds(v)[0]
    assert h_bounds(w)[1] < 2
    first = j_bounds(u)[0]
    gap = j_bounds(w)[0] - j_bounds(v)[1]
    assert first > 34 and gap > F(21, 100)
    print("Rational lower bounds, displayed rounded", float(first), float(gap))


def dot(p, q):
    return sum(x * y for x, y in zip(p, q))


def cross(x, y):
    return tuple(x[i - 2] * y[i - 1] - x[i - 1] * y[i - 2] for i in range(3))


def neg(p):
    return tuple(-x for x in p)


def modes(rng):
    # Real Fourier polynomials with coefficient i v[k] at frequency k.
    wave = [
        (1, 0, 0),
        (0, 1, 0),
        (0, 0, 2),
        (1, 1, 0),
        (1, -1, 0),
        (1, 0, 2),
        (1, 1, 2),
        (0, 1, 2),
        (2, 1, 0),
        (2, 1, 2),
    ]
    v = {}
    for p in wave:
        a = cross(p, [rng.randint(-5, 5) for _ in range(3)])
        assert dot(p, a) == 0
        v[p], v[neg(p)] = a, neg(a)
    return v


def rate(v, w, g, j):
    # Test the advective rate of change -v.grad w against
    # (-Laplacian)^j g. Projection drops out by transversality.
    y = 0
    for p, q in product(v, w):
        k = tuple(a + b for a, b in zip(p, q))
        if k in g:
            y += dot(k, k) ** j * dot(v[p], q) * dot(w[q], g[k])
    return y


def triads(f, g, h):
    for p, q in product(f, g):
        r = tuple(-x - y for x, y in zip(p, q))
        if r in h:
            yield p, q, r, f[p], g[q], h[r]


def split_energy(rng):
    # v and w deliberately overlap, as they may after launch.
    v, w = modes(rng), modes(rng)
    # First half-rate before (13), cubic contraction of two Hessians
    # and the symmetric gradient. Multiply by two to clear fractions.
    x1 = x2 = 0
    for p, q, r, a, b, c in triads(v, v, v):
        x1 -= (dot(a, c) * dot(b, r) + dot(a, r) * dot(b, c)) * dot(p, q) ** 2
        x2 -= (
            2 * dot(a, c) * (dot(b, r) * dot(p, q) + dot(q, r) * dot(p, b)) * dot(p, r)
        )
    assert x1 + x2 == 2 * rate(v, v, v, 2)
    # Second half-rate, split into two strain terms, one Hessian,
    # and the self-interaction replaced by the trace of the strain cube.
    y1 = y2 = y3 = y4 = 0
    for p, q, r, a, b, c in triads(w, v, w):
        y1 += dot(a, c) * (dot(b, r) * dot(p, q) + dot(q, r) * dot(p, b))
    for p, q, r, a, b, c in triads(w, w, v):
        y2 += (dot(a, c) * dot(b, r) + dot(a, r) * dot(b, c)) * dot(p, q)
        y3 += dot(a, c) * dot(b, r) * dot(p, r)
    for p, q, r, a, b, c in triads(w, w, w):
        # Trace of three rank-one tensor products summed over both
        # orders of each factor. Here A=-v k^t is the gradient.
        for (l, u), (m, s), (n, z) in product(
            ((a, p), (p, a)), ((b, q), (q, b)), ((c, r), (r, c))
        ):
            y4 += dot(u, m) * dot(s, n) * dot(z, l)
    assert y1 == 2 * rate(v, w, w, 1)
    assert y2 + 2 * y3 == 2 * rate(w, v, w, 1)
    assert y4 == 6 * rate(w, w, w, 1)
    return [bool(s) for s in (x1, x2, y1, y2, y3, y4)]


def J(x):
    if x == 0:
        return 0.0
    a, b, k = map(float, (A, B, K))

    def h(u):
        return (b / a) ** 2 * (1 / (4 * u * u) + 1 / (3 * u) - log1p(3 / u) / 9)

    lo, hi = 0.0, 1.0
    while h(hi) > x:
        hi *= 2
    for _ in range(90):
        m = (lo + hi) / 2
        if h(m) > x:
            lo = m
        else:
            hi = m
    return (
        24 * k / (a * b) * (log((hi + 3) / (hi + 1 / 3)) / 32 + 1 / (12 * (1 + 3 * hi)))
    )


if __name__ == "__main__":
    constants()
    rng = Random(71358)
    tests = [split_energy(rng) for _ in range(48)]
    visible = [sum(s) for s in zip(*tests)]
    assert min(visible) > 40
    print("48 pairs passed, counts detecting a dropped term", visible)
    print("delay,lower_cost")
    last = float("inf")
    for x in [0.0, *(10 ** (-5 + i / 4) for i in range(21))]:
        y = J(1 + x) - J(x)
        assert 0.21 < y < last
        last = y
        print(f"{x:.9g},{y:.11g}")
