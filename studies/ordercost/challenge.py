# /// script
# requires-python = ">=3.12"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Schur complement jets through t^2 and v at t=v=0.
Independent exact test of the two limiting constants.
Run with uv run --python 3.12 challenge.py.
"""

from flint import fmpq as Q
from math import prod


class Jet:
    def __init__(self, a, b=0, c=0, d=0):
        self.a, self.b, self.c, self.d = map(Q, (a, b, c, d))

    def __add__(x, y):
        return Jet(x.a + y.a, x.b + y.b, x.c + y.c, x.d + y.d)

    def __sub__(x, y):
        return Jet(x.a - y.a, x.b - y.b, x.c - y.c, x.d - y.d)

    def __mul__(x, y):
        return Jet(
            x.a * y.a,
            x.a * y.b + x.b * y.a,
            x.a * y.c + x.b * y.b + x.c * y.a,
            x.a * y.d + x.d * y.a,
        )

    def inv(x):
        return Jet(1 / x.a, -x.b / x.a**2, (x.b**2 - x.c * x.a) / x.a**3, -x.d / x.a**2)


def run(k):
    l = k // 2 - 1
    xs = [i * (i + 1) for i in range(1, l + 1)]
    shift = 1 - k % 2
    size = l + 1 + k % 2
    m0 = [Q(1)] + [Q(2 * sum(x**u for x in xs), k) for u in range(1, k)]
    moment = [
        Jet(m0[u], Q(2 * (u == 1), k), Q(2 * (u == 2), k), -u * (2 * u - 1) * m0[u - 1])
        for u in range(k)
    ]
    A = [[moment[i + j + shift] for j in range(size)] for i in range(size)]
    for i in range(size - 1):
        d = A[i][i].inv()
        assert d.a > 0
        for j in range(i + 1, size):
            q = A[j][i] * d
            for h in range(i + 1, size):
                A[j][h] = A[j][h] - q * A[i][h]
    jet = A[-1][-1]
    f = prod(xs) ** 2
    g = [prod(a - b for b in xs if b != a) for a in xs]
    assert jet.a == 0 and jet.d < 0
    if k % 2:
        assert jet.b == 0 and jet.c == Q(2 * f, 3 * k)
        assert jet.d == -Q(8 * sum(a**3 * r**2 for a, r in zip(xs, g)), k)
    else:
        assert jet.b == Q(2 * f, k)
        assert jet.d == -Q(2 * f + 8 * sum(a**2 * r**2 for a, r in zip(xs, g)), k)
    return -(jet.c if k % 2 else jet.b) / jet.d


for k in range(4, 61):
    q = run(k)
    if k <= 9 or k >= 58:
        print(k, float(q))
print("all 57 orders passed")
