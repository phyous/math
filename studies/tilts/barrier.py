# /// script
# requires-python = ">=3.12"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Global lower certificate for Ye's central path score, not a circuit lower bound."""

from fractions import Fraction as F
from functools import cache
from math import comb

from flint import arb as A
from flint import ctx

ctx.prec = 128
G = A(377309784084) / 10**12
P = 2 / (1 + 2 * G)
DISCOUNT = 2 ** (-G)
LO = F(1, 1024)
HI = F(99, 100)
END = F(3, 4)


def ball(x):
    return A(x.numerator) / x.denominator


def coeff(K=40, H=16):
    # Row j integrates t^(2j) (1-t^2)^k against the binomial coefficient.
    out = []
    for j in range(H + 1):
        e = -F(comb(2 * j, j), 4**j * (2 * j - 1)) * (2 if j == H else 1)
        row = [e / (2 * j + 1)]
        for k in range(1, K + 1):
            row.append(row[-1] * (2 * k - 1) / (2 * k + 2 * j + 1))
        out.append(tuple(map(ball, row)))
    return out


C = coeff()


def horner(row, x):
    w = row[-1]
    for a in row[-2::-1]:
        w = a + x * w
    return w


@cache
def M(x):
    v = ball(x)
    return (v**P + (1 - v * v) ** (P / 2)) ** (1 / P)


@cache
def scaled(x):
    v = ball(x)
    return v * v / (1 - v * v)


@cache
def first(x):
    a = ball(x)
    root = a * (1 - a * a).sqrt()
    return tuple(root * horner(row, a * a) for row in C)


@cache
def gap(x, y):
    z = scaled(x) * scaled(y)
    return 1 + ball(y) * horner(first(x), z) - DISCOUNT * M(x) * M(y)


def small():
    assert 1 < P < 2 and 0 < G < 1
    assert ball(LO) ** (P - 1) < A(39) / 100, "small price exponent"
    assert (1 + ball(LO)) * max(M(F(9, 20)), M(F(9, 10))) * DISCOUNT < 1
    assert DISCOUNT * A(1142) / 1000 * A(11) / 10 < 1
    # min r sqrt(1-r^2) for r in [9/20,9/10], and a small residual radical
    assert A(39) / 100 < A(999) / 1000 * min(
        ball(x) * (1 - ball(x) ** 2).sqrt() for x in (F(9, 20), F(9, 10))
    )
    assert scaled(LO) * scaled(F(9, 10)) < A(1) / 10000
    assert (1 - ball(LO) ** 2).sqrt() * A(9) / 20 * A(999) / 1000 > A(39) / 100


def main():
    if not __debug__:
        raise RuntimeError("Run without -O.")
    small()
    stack = [(LO, HI, LO, END, 0)]
    leaves = empty = depth = 0
    while stack:
        a, b, c, d, n = stack.pop()
        if a + c * c > 1:
            empty += 1
            continue
        depth = max(n, depth)
        assert n <= 36, ("central path barrier", a, c, gap(a, c))
        if b * b * d * d * 2 <= (1 - b * b) * (1 - d * d):
            ex = ball(b - a) ** 2 / (1 - ball(b) ** 2) ** (A(3) / 2)
            ey = ball(d - c) ** 2 / (1 - ball(d) ** 2) ** (A(3) / 2)
            allowance = (ex + ey) / 8
            if all(gap(x, y) > allowance for x in (a, b) for y in (c, d)):
                leaves += 1
                continue
        m = (a + b) / 2
        k = (c + d) / 2
        stack.extend(
            (x, y, z, w, n + 1)
            for x, y in ((a, m), (m, b))
            for z, w in ((c, k), (k, d))
        )
    print(
        "Passed boxes",
        leaves,
        "outside",
        empty,
        "largest depth",
        depth,
        "vertices",
        gap.cache_info().misses,
    )
    assert (leaves + empty) % 3 == 1 and leaves > 0
    print("Central score exceeds", G)


if __name__ == "__main__":
    main()
