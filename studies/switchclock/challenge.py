# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0", "scipy==1.18.1"]
# ///
"""Exact renewal calculation and independent dual lower bounds."""

from fractions import Fraction as Q
from math import sqrt
from scipy.special import airy, ai_zeros
import numpy as np


def regenerative(u, v):
    a = 1 / (1 + u)
    b = 1 / (2 * v)
    M = 1 + 1 / u
    t = Q(1, 2) + M * a + (M - 1) * b
    h = 2 * M / t
    asym = (2 - h * (a + b)) ** 2 * M * (M - 1) + h * h * (Q(1, 4) + M * a * a + (M - 1) * b * b)
    return h * h * t / asym


assert regenerative(Q(10, 3), Q(3, 2)) == Q(351, 140)
print("renewal", regenerative(Q(10, 3), Q(3, 2)))


def derivative_order(x, y, G):
    def h(x, D):
        return (x * x - 2 * D) / (D * (D + x) ** 2)

    def f(x, y):
        return ((y + 1) * h(x, G) + h(x, G + y)) / (y + 2)

    return f(x, y) < f(y, x)


k = 0
for d in [Q(2), Q(21, 10), Q(5), Q(99), Q(10**12)]:
    S = [Q(0), Q(1, 10**12), Q(1, 3), Q(1), Q(3), Q(16), Q(10**18)]
    for x in S:
        for y in S:
            if x < y:
                assert derivative_order(x, y, d)
                k += 1
print("ordered derivatives", k)
# At R=5G, m<1/5. Any admissible law has n>=0, and the dual mass at large n
# is minimized at the leftmost lattice site in the constant extension.
alpha = -ai_zeros(1)[0][0]


def dual(H, delta, B):
    G = H**3
    R = 5 * G
    m = G / (R + 1)
    n = np.arange(int(np.ceil(B * H + m)) + 2)
    x = (n - m) / H
    v, d, _, _ = airy(np.minimum(x, B) + delta - alpha)
    t = d / (H * v)
    D = (
        2 * (n[:-1] - m) * (1 + 2 * t[:-1])
        + (G - n[:-1]) * (2 * (t[:-1] - t[1:]) - t[:-1] ** 2 - t[1:] ** 2)
    ) / H
    assert t[-1] > -0.5
    print(H, delta, B, float(D.min()), "vs", 2 * alpha)
    assert D.min() <= 2 * alpha
    return D.min()


a = [dual(2**j, max(0.005, 2 ** (-j / 4)), 10 + j) for j in (4, 6, 8, 10, 12, 14)]
assert a[-1] > 4.2
