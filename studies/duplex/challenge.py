"""Verify orbital projection and probability controls in the blind physical audit."""

from fractions import Fraction as Q
from math import asin, pi, sqrt

# Circular Kepler binary with drift cancelling the amplitude at tangency.
# f = 1 - cos(theta). Fraction of one period satisfying |f| < eta.
for k in range(3, 40):
    a = 2.0**-k
    ratio = 2 * asin(sqrt(a / 2)) / (pi * sqrt(a))
    assert 0.45 < ratio < 0.46
print("Grazing binary exponent 1/2 confirmed for 37 angular apertures.")
# Nominal fixed g=2. A short standard shift at stop one can lie entirely
# inside a tangency window even far above numerical equality tolerances.
for n in range(4, 20):
    shift_log2 = -10 * n * n + 3 * (n + 1)
    log2_threshold = -n
    assert 2 * shift_log2 - 1 < log2_threshold  # 1-cos(x) <= x²/2
    fixed_arc_log2 = -6 - 3 * n + 3 * (n + 1)
    assert fixed_arc_log2 == -3
print("Short-shift obstruction and local-arc fix checked on 16 scales.")
# An abstract subprobability law with positive marginals and poor diagonal.
count = 140
a = [Q(1, 2 ** (i + 3)) for i in range(count)]
m = [Q(1, 2 ** (i + 1)) for i in range(count)]


def entry(i, j):
    return a[i] * m[j] + a[j] * m[i]


total = Q(0)
for i in range(count):
    for j in range(count):
        p = entry(i, j)
        total += p
        assert p >= a[i] * m[j] and p >= a[j] * m[i]
    assert entry(i, i) / m[i] == Q(1, 2 ** (i + 2))
assert total < Q(1, 2)
print("Checked all 19600 entries and 140 exact diagonal deficits.")
