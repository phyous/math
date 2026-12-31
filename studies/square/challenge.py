"""Rational constants for the two-prefix variant. Python standard library."""

from fractions import Fraction as Q

a = Q(1, 160)
p = Q(2, 25)
for m in range(2, 151):
    assert Q((m - 1) ** 2, m**3) > a
# w=1/beta, 0<=w<=wmax.
wmax = Q(1, 150)
r = 1 + a * wmax
pad = 1 / (1 - wmax)
const_floor = 1 - p * (1 + (1 + 1 / p) * a) - a / p
penalty = 1 + (1 + 1 / p) * a + (p + wmax) * a + a / p * pad
gain = (1 - wmax) / p
assert const_floor > Q(835, 1000) and gain > penalty
c1 = (p + wmax) * (r + a + r * pad)
assert c1 < Q(18, 100)
A = r - Q(835, 1000) * (1 - wmax)
assert A < Q(171, 1000)
c = Q(1, 20)
assert Q(123, 100) - r - A - a > c
H0 = Q(9, 10)
for v in (4 * pad / H0 + 8 * wmax + H0 * wmax, 4 * pad * wmax + 8 * wmax + 1):
    assert v < Q(214, 100) ** 2
assert 2 * a / (c * H0) < Q(53, 100) ** 2
assert c > a * Q(267, 100) ** 2
assert (1 - H0) * (Q(835, 1000) * (1 - wmax) - 10 * r * wmax) > 12 * a
assert Q(18, 100) - Q(171, 1000) > a * Q(12, 10)
assert 1 - wmax - a - Q(18, 100) > 0
print(
    "two-prefix certificate", a, "B normalized lower", const_floor, "other coefficient", float(c1)
)
