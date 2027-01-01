"""Independent native-inclusion comparison on exact six-step spectra."""

from fractions import Fraction as F
from functools import cache
from itertools import product
from math import prod
from random import Random


def challenge(q, D, count):
    @cache
    def g(n, r):
        if not 0 <= r <= n:
            return 0
        if not r:
            return 1
        return g(n - 1, r - 1) + q**r * g(n - 1, r)

    @cache
    def incl(x, y, a, t):
        if t > min(a, D - x, D - y):
            return F()
        # Unnormalised lifts from harmonic t-subspaces.
        return prod(
            F(q ** (j + 1 - t) - 1, q ** (j + 1) - 1) for j in range(a, x)
        ) * prod(
            F(q**t * (q ** (D - j - t) - 1), q ** (D - j) - 1) for j in range(a, y)
        )

    @cache
    def sizes(x, y, a):
        native = g(x, a) * g(D - x, y - a) * q ** ((x - a) * (y - a))
        loose = g(x, a) * g(D - a, y - a)
        assert native <= loose
        return native, loose

    @cache
    def native(x, y, a, t):
        def cost(r):
            j = r - a
            return (-1) ** j * q ** (j * (j - 1) // 2) * g(r, a)

        return sum(
            cost(r) * sizes(x, y, r)[1] * incl(x, y, r, t)
            for r in range(a, min(x, y) + 1)
        ) / F(sizes(x, y, a)[0])

    def all_steps():
        for x, y in product(range(D + 1), repeat=2):
            for a in range(max(0, x + y - D), min(x, y) + 1):
                yield x, y, a

    for x, y, a in all_steps():
        assert native(x, y, a, 0) == incl(x, y, a, 0) == 1
        for t in range(min(x, y, D - x, D - y) + 1):
            # Invert native modes back to down-up.
            val = sum(
                g(r, a) * sizes(x, y, r)[0] * native(x, y, r, t)
                for r in range(a, min(x, y) + 1)
            )
            assert val == sizes(x, y, a)[1] * incl(x, y, a, t)

    def check(walk):
        tr = F()
        bound = F()
        d = min(min(v[0], D - v[0]) for v in walk)
        u = min(min(a, D - x, D - y) for x, y, a in walk)
        assert u <= d
        for t in range(d + 1):
            mult = g(D, t) - g(D, t - 1)
            tr += mult * prod(native(*v, t) for v in walk)
            bound += mult * prod(incl(*v, t) for v in walk)
        N = prod(sizes(*v)[0] for v in walk)
        Q = prod(sizes(*v)[1] for v in walk)
        assert (tr * N).denominator == (bound * Q).denominator == 1
        assert 0 <= tr * N <= bound * Q
        for x, y, a in walk:
            assert tr * sizes(x, y, a)[0] <= g(D, y)
        defect = sum(x - a for x, y, a in walk)
        A = max(t * (D - t - defect) for t in range(u + 1))
        ps = sum(
            max(
                t * (D - t) - 3 * t * (x + y - 2 * a)
                for t in range(min(a, D - x, D - y) + 1)
            )
            for x, y, a in walk
        )
        assert 6 * A <= ps
        return tr, bound

    rng = Random(721311)
    zeros = 0
    for i in range(count):
        dim = [rng.randrange(1, D) for _ in range(6)]
        walk = [
            (x, y, rng.randint(max(0, x + y - D), min(x, y)))
            for x, y in zip(dim, dim[1:] + dim[:1])
        ]
        r, u = check(walk)
        zeros += int(r == 0)
    r, u = check([(1, 1, 1)] * 5 + [(1, 1, 0)])
    assert r == 0 and u == 1
    print(q, D, count, "closed walk tests,", zeros, "empty exact walks")


if __name__ == "__main__":
    for q in (2, 3, 11, 101):
        challenge(q, 12, 2000)
