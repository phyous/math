"""Exact interval recheck of all possible stationary points for 0 < h <= 1/sqrt(6).
Endpoints are integers in units 2^(-40). All divisions and square roots round out.
"""

from collections import Counter
from math import isqrt

Q = 2**40


class Interval:
    def __init__(self, lo, hi=None):
        assert hi is None or lo <= hi
        self.lo, self.hi = lo, lo if hi is None else hi

    def __add__(self, z):
        return Interval(self.lo + z.lo, self.hi + z.hi)

    def __sub__(self, z):
        return Interval(self.lo - z.hi, self.hi - z.lo)

    def __mul__(self, z):
        assert self.lo >= 0 and z.lo >= 0
        return Interval((self.lo * z.lo) // Q, -((-self.hi * z.hi) // Q))

    def __truediv__(self, z):
        assert self.lo >= 0 and z.lo > 0
        return Interval(self.lo * Q // z.hi, -((-self.hi * Q) // z.lo))

    def root(self):
        return Interval(isqrt(self.lo * Q), isqrt(self.hi * Q) + 1)

    def excludes(self, z):
        return self.lo > z.hi or self.hi < z.lo

    def width(self):
        return self.hi - self.lo

    def halves(self):
        m = (self.lo + self.hi) // 2
        return Interval(self.lo, m), Interval(m, self.hi)


zero, one, two, three, four = [Interval(i * Q) for i in range(5)]


def derivatives(t, d):
    # principal square root of 1+t+id has real part a, imaginary part b.
    c = one + t
    r = (c * c + d * d).root()
    a = ((r + c) / two).root()
    b = d / (two * a)
    y = one + r + two * a
    M = two * (a + c) / (r * y)
    L = two * (b + d) / (r * y)
    sq = (one + four * a + four * r) / (r * r * r * y * y)
    return M, L, sq


def verify(n, u, w):
    # u=d/n, w=t/n, v=1/(1/(4h)+l), y=(h times the trace).
    rad = u * u + w * w
    if rad.lo >= Q:
        return "outside"
    v = n * Interval(max(0, Q - rad.hi), Q - rad.lo) / two
    y = n * (one + rad) / two
    if (three * y * y).lo > 32 * Q:
        return "trace"
    d, t = n * u, n * w
    x = n * ((one - u) * (one - u) + w * w)
    l = derivatives(zero, x)[1]
    if (v * ((three / two).root() + two * l)).lo > 2 * Q:
        return "scale"
    M, L, sq = derivatives(t, d)
    if (v * (two * l + L)).excludes(two * u):
        return "u"
    if (v * M).excludes(two * w):
        return "w"
    if x.hi <= Q and (sq * n * n * y * y).hi < 4 * Q:
        return "certified"
    return None


def main():
    stack = [(Interval(0, 5 * Q), Interval(0, Q), Interval(0, Q), 0)]
    counts = Counter()
    depth = 0
    while stack:
        n, u, w, k = stack.pop()
        depth = max(depth, k)
        test = verify(n, u, w)
        if test is not None:
            counts[test] += 1
            continue
        assert k < 60, (n.hi / Q, u.hi / Q, w.hi / Q)
        xs = [n, u, w]
        i = max(range(3), key=lambda i: xs[i].width() * (1 if i == 0 else 5))
        for half in xs[i].halves():
            xs[i] = half
            stack.append((*xs, k + 1))
    print("Terminal boxes", sum(counts.values()), "depth", depth, dict(counts))


if __name__ == "__main__":
    main()


def check_power_sums():
    from math import comb

    for q in range(2, 401):
        k = (q + 1) // 2
        # Harmonic index q in cos^(4k), measured in units of 2.
        assert 2 * (k - 1) < q <= 2 * k < 2 * q
        assert 4 * q * comb(4 * k, 2 * k - q) == k * (8 if q % 2 == 0 else 16 * q)
    print("Newton power-sum coefficients through q = 400 agree")


if __name__ == "__main__":
    check_power_sums()
