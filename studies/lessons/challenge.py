"""Check sharpened information costs and asymmetric majority interpolation."""

from fractions import Fraction as F
from itertools import pairwise, product
from math import log, log1p


def kl(p, q):
    if p == q:
        return 0.0
    return p * log(p / q) + (1 - p) * log((1 - p) / (1 - q))


def cost(x, y, u):
    # On a tie one may randomize in any proportion. Here x and y are
    # ordered vectors of the two laws with distinct likelihood ratios.
    s = F(0)
    vals = []
    for i in range(len(x)):
        p = x[i] / (x[i] + y[i])
        risk = None
        for j in range(81):
            v = F(j, 80)
            a = sum(x[i + 1 :]) + x[i] * v
            b = sum(y[i + 1 :]) + y[i] * v
            r = (1 - p) * a + p * (1 - b)
            if risk is None:
                risk = r
            assert risk == r > 0
            eff = ((1 - p) * kl(a, b) + u * p * kl(b, a)) / r
            vals.append((j, eff))
            if j in (0, 80):
                s = max(s, eff)
    assert max(t[1] for t in vals) <= s + 1e-13
    return 0.5 * (1 + u) / s


def finite(N, c):
    # Symmetric priors imply the symmetrized divergence test at error E/N.
    def run(e):
        z = e / N
        return c * kl(1 - z, z)

    l, h = 0.0, N / 2
    for _ in range(90):
        mid = (l + h) / 2
        if run(mid) > mid:
            l = mid
        else:
            h = mid
    return l


def majority(x, y, z):
    # Direct probability by enumerating at least two successes.
    return sum(
        (x if a else 1 - x) * (y if b else 1 - y) * (z if c else 1 - z)
        for a, b, c in product([0, 1], repeat=3)
        if a + b + c >= 2
    )


def checksteps(start, end):
    vec = [start, end]
    for level in range(6):
        maxgap = max(abs(log(a) - log(b)) for a, b in pairwise(vec))
        Q = maxgap
        top = []
        for j in range(3 ** (level + 1) + 1):
            p, r = divmod(j, 3)
            top.append(majority(*[vec[p + (k < r)] for k in range(3)]))
        # The mean value bound needs a relative bound throughout each move.
        s = 1 - 1 / (1 + 2 * (2.718281828459046**Q))
        assert min(top) > 0 and max(top) < 0.5
        assert (
            max(abs(log(a) - log(b)) for a, b in pairwise(top)) <= Q * s + 2.0e-12
        )
        assert (
            max(abs(log1p(-a) - log1p(-b)) for a, b in pairwise(top))
            <= Q * s + 2.0e-12
        )
        vec = top
    return len(vec) - 1


def main():
    x = tuple(map(F, ("3/5", "3/10", "1/10")))
    c = cost(x, x[::-1], 1)
    old = 1 / (7 * 0.5 * log(6))
    print("Lower constants", old, c, "N=1000000", finite(10**6, c))
    assert c > 1.5 * old
    for w in range(1, 51):
        assert cost(x, x[::-1], F(w, 25)) <= c + 1.0e-12
    # At the two binary endpoints the refined and original bounds coincide.
    for b in range(11, 20):
        y = (F(b, 20), 1 - F(b, 20))
        assert abs(cost(y, y[::-1], 1) - float(y[1]) / kl(*y)) < 1.0e-12
    print(
        "Last-layer interpolation steps",
        sum(
            checksteps(a, b)
            for a, b in (
                (0.002, 0.0001),
                (0.0001, 0.002),
                (0.01, 0.012),
                (0.003, 0.005),
            )
        ),
    )


if __name__ == "__main__":
    main()
