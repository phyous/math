"""Alternative exact checks for the planar incidence argument.

Build the six tests in section 7 directly from the printed coefficients.
Use homogeneous polynomial operations instead of interpolation. Check
nonnegativity on the two positive half-lines by rational subdivisions.
The final tests concern the algebra and losses in the table argument.
No code or arrays from the main checking program are imported.
"""

import re
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import comb, factorial, prod
from pathlib import Path

if not __debug__:
    raise RuntimeError("Assertions must be enabled")


class Poly:
    """Integer coefficients in u and v in a sparse rectangular array."""

    def __init__(self, terms):
        self.c = {k: n for k, n in terms.items() if n}

    def __add__(self, x):
        a = self.c.copy()
        for k, n in x.c.items():
            a[k] = a.get(k, 0) + n
        return Poly(a)

    def __sub__(self, x):
        return self + (-1) * x

    def __rmul__(self, x):
        return Poly({k: x * n for k, n in self.c.items()})

    def __mul__(self, x):
        a = {}
        for (i, j), n in self.c.items():
            for (k, l), m in x.c.items():
                y = i + k, j + l
                a[y] = a.get(y, 0) + n * m
        return Poly(a)

    def __pow__(self, k):
        assert k >= 0
        a = one
        for _ in range(k):
            a = a * self
        return a

    def dense(self, m, n):
        assert all(0 <= i <= m and 0 <= j <= n for i, j in self.c)
        return tuple(
            tuple(self.c.get((i, j), 0) for i in range(m + 1)) for j in range(n + 1)
        )


zero = Poly({})
one = Poly({(0, 0): 1})
u = Poly({(1, 0): 1})
v = Poly({(0, 1): 1})


def integer(x):
    assert x == int(x)
    return int(x)


def build(data):
    # a=u/(1+u), b=v/(1+v). Each block retains its own denominator.
    H = (one + u) ** 2 + u**2
    G = one + 2 * u
    N = 2 * u * (one + u)
    C = v - one
    W = v + one
    L = 2 * (2 * H * W - G * C)
    P = G**2 * W
    Q = W
    D = L - P - Q
    scale = 4**6
    powers = [L**j for j in range(13)]

    def harmonic(A, B, E):
        X, Z = 3 * A - L, B - E
        t = X**2 + 3 * Z**2
        real, imag = one, zero
        power = [(real, imag)]
        for _ in range(12):
            real, imag = real * X - 3 * imag * Z, real * Z + imag * X
            power.append((real, imag))
        odd, even = zero, zero
        for m, n, o, h in data:
            jac = zero
            for k in range(n + 1):
                w = F(
                    scale
                    * comb(n + m, n - k)
                    * prod(2 * n - 1 - 2 * j for j in range(k)),
                    factorial(k) * 2**k,
                )
                jac = jac + integer(w) * (t**k) * ((t - L**2) ** (n - k))
            factor = jac * powers[12 - m - 2 * n]
            even = even + h * power[m][0] * factor
            odd = odd + o * power[m][1] * factor
        return odd, even

    a, b = harmonic(P, Q, D)
    c, d = harmonic(Q, D, P)
    f, r = a - c, b - d
    cosines = [one, C]
    for _ in range(2, 11):
        cosines.append(2 * C * cosines[-1] - W**2 * cosines[-2])
    T = H**20 * W**10
    angular = 1029000 * T
    for j, l, weight in [
        (2, 20, 446466),
        (3, 12, 559855),
        (4, 3, 264638),
        (5, 1, 799),
        (8, 1, 1149),
        (8, 20, 71106),
        (9, 20, 66746),
        (10, 20, 25431),
    ]:
        angular = angular + weight * (G**l) * (H ** (20 - l)) * cosines[j] * (
            W ** (10 - j)
        )
    for delta in [F(0), F(1, 4), F(1, 2), F(1)]:
        radial = sum(
            w * (min(delta, t) - t + t * t - t**3 / 3)
            for w, t in [(59482, F(1, 4)), (338549, F(1, 2))]
        )
        rhs = 192 * angular + integer(192 * radial) * (2 * N * H - N**2) * H**18 * W**10
        rhs = (
            rhs
            + 6543228
            * (integer(192 * delta - 96) * N * H**2 + 32 * N**3)
            * H**17
            * W**10
        )
        poly = (192 * f + integer(192 * delta) * r) * T - scale * powers[12] * rhs
        yield poly.dense(64, 22)
    for e in [1, -1]:
        poly = (
            (f + e * r) * H + scale * powers[12] * (1362000 * H - (6856430 * e) * N)
        ) * W
        yield poly.dense(26, 13)


@cache
def factors(m):
    return [[comb(m - i, j - i) for i in range(j + 1)] for j in range(m + 1)]


def divide(row):
    # P(u) -> (2+u)^m P(u/(2+u)) and P(1+2u).
    def left(coefs):
        m = len(coefs) - 1
        return tuple(
            sum(a * b for a, b in zip(coefs, cs)) << (m - j)
            for j, cs in enumerate(factors(m))
        )

    return left(row), left(row[::-1])[::-1]


def verify(a, depth=0):
    if min(map(min, a)) > 0:
        return 1, depth
    assert depth < 25
    l, r = zip(*(divide(row) for row in a))
    i, d = verify(tuple(zip(*l)), depth + 1)
    j, e = verify(tuple(zip(*r)), depth + 1)
    return i + j, max(d, e)


def sphere():
    doc = Path("paper.md").read_text()
    data = [
        tuple(map(int, x))
        for x in re.findall(r"\((\d+),\s*(\d+),\s*(-?\d+),\s*(-?\d+)\)", doc)
        if int(x[2]) > 500 or int(x[2]) < -500
    ]
    assert len(data) == 30 and len({(m, n) for m, n, _, _ in data}) == 30
    surface_energy(data)
    result = [verify(p) for p in build(data)]
    assert result == [(19, 8), (17, 8), (31, 8), (26, 12), (7, 5), (9, 5)]
    print("Positive coefficient tests with the radial parameter split first", result)


def surface_energy(data):
    # Cartesian integration on the sphere, without assuming harmonic
    # orthogonality or an eigenvalue formula. Here u,v denote X,Y.
    r = u**2 + v**2
    odd = even = zero
    scale = 4**6
    for m, n, o, h in data:
        real, imag = one, zero
        for _ in range(m):
            real, imag = real * u - imag * v, real * v + imag * u
        jac = zero
        c = F(comb(n + m, n))
        for j in range(n + 1):
            jac = jac + integer(scale * c) * (r**j) * ((r - one) ** (n - j))
            c *= F((2 * n - 1 - 2 * j) * (n - j), 2 * (j + 1) * (m + j + 1))
        odd = odd + o * imag * jac
        even = even + h * real * jac

    def df(p):
        a = Poly({(i - 1, j): i * t for (i, j), t in p.c.items() if i})
        b = Poly({(i, j - 1): j * t for (i, j), t in p.c.items() if j})
        return a * a + b * b - (a * u + b * v) ** 2

    def dfact(j):
        return prod(range(j, 0, -2))

    def moment(i, j):
        return (
            F(dfact(i - 1) * dfact(j - 1), dfact(i + j + 1))
            if i % 2 == j % 2 == 0
            else F(0)
        )

    grad = df(odd) + df(even)
    D = sum(c * moment(*k) for k, c in grad.c.items()) * F(4, 3 * (scale * 10**6) ** 2)
    assert F("18.59524") < D < F("18.59525")
    print("Direct integral of both squared tangential gradients", float(D))


def laurent():
    # Section 11: use dictionaries of powers of a formal unit,
    # retaining the multiplicities in both row bounds.
    def mul(p, q):
        z = Counter()
        for a, b in product(p, q):
            z[a + b] += p[a] * q[b]
        return {a: b for a, b in z.items() if b}

    def neg(p):
        return {i: -v for i, v in p.items()}

    def sub(p, q):
        z = Counter(p)
        z.subtract(q)
        return {i: v for i, v in z.items() if v}

    def determinant(a, b, c, d):
        return sub(mul(a, d), mul(b, c))

    t, h = 100, 101
    a, b, c, d = (
        {t: 1},
        {h: 1},
        {i: 1 for i in range(1 - t, t, 2)},
        {i: 1 for i in range(1 - h, h, 2)},
    )
    e, f, g, j = {-t: 1}, {-h: 1}, neg(c), neg(d)
    assert determinant(a, b, c, d) == {0: 1}
    assert determinant(e, f, g, j) == {0: -1}
    # solve A+ R = - A- by Cramer's rule
    entries = tuple(
        neg(p)
        for p in [
            determinant(e, b, g, d),
            determinant(f, b, j, d),
            determinant(a, e, c, g),
            determinant(a, f, c, j),
        ]
    )
    assert determinant(*entries) == {0: -1}
    caps = [(max(map(abs, p)), sum(map(abs, p.values()))) for p in entries]
    assert all(max(pair) <= 202 for pair in caps)
    print("Laurent degree and coefficient sum pairs", caps)


def tail():
    # Check both sides of the admissible rare-tail parameter window.
    # e^100 > 10^43 follows from the series. Check the other side by
    # exponentiation rather than by numerically estimating a root.
    sigma = F(4, 10**43)
    assert sum(F(100**j, factorial(j)) for j in range(101)) > 10**43
    assert F("1.08") / 10**43 + F("3.68") * sigma < 4 * sigma
    hi = F("1e-12") - 80 * sigma
    assert (hi / (101 * F(".75"))) ** 100 > sigma**33
    # A smaller value can invalidate the first test.
    assert F("1.08") / 10**43 + F("3.68") * sigma / 10 > 4 * sigma / 10
    # Selection deductions using integral bounds in units of U.
    cap = 101 * 10**16
    threshold = 101 * 10**22
    lost = F(202, threshold) * cap
    p = (F(".33") - lost - F(".20")) / cap
    bins = threshold * 100 + 1
    assert p / bins > F(1, 10**50)
    print(
        "Minimum probability in an interval of actual heights exceeds", float(p / bins)
    )


if __name__ == "__main__":
    sphere()
    laurent()
    tail()
