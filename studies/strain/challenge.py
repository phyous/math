"""Exact, per-frequency test of the terminal filter by a polynomial pulse.

This waveform vanishes to second order at both endpoints and differs
from the smooth bump in check.py. No PDE or integral over frequencies.
"""

from fractions import Fraction as F
from itertools import product


def heat(p, c):
    # (d/ds+c)p on the unit time interval
    return [
        c * x + ((i + 1) * p[i + 1] if i + 1 < len(p) else 0) for i, x in enumerate(p)
    ]


def terminal(p, a):
    # Solve y' + a y = p with y(0) = 0, by a polynomial particular
    # solution. Return the coefficients of 1, exp(-a) in y(1).
    poly = [F(0)] * (len(p) + 1)
    for i in reversed(range(len(p))):
        poly[i] = (p[i] - (i + 1) * poly[i + 1]) / a
    return sum(poly), -poly[0]


def test():
    total = 0
    zlist = [F(0), F(1, 100), F(1, 2), F(2, 3), F(4, 3), F(1), F(10), F(100)]
    laws = [(F(1), F(0))] + [(F(-4, 3), F(b)) for b in [F(8001, 10000), 1, 2]]
    chi = [F(0), F(0), F(1), F(-2), F(1)]
    for (linear, quad), z, c in product(laws, zlist, [F(1, 16), F(1), F(8)]):
        source = heat(heat(chi, c), c)
        g = 1 + z * (linear + quad * z)
        gp = linear + 2 * quad * z
        assert g + 2 * z * gp > 0, "radial stress lost coercivity"
        active = 0
        for n3sq in [F(1, 5), F(1, 3), F(1, 2)]:
            # squared norm after projection, computed before normalizing E
            beta = (1 + 3 * n3sq - (1 - 3 * n3sq) ** 2) / 6
            a = c * (g + 4 * z * gp * beta)
            assert a > 0
            direct = terminal(source, a)
            predicted = tuple(t * (c - a) ** 2 for t in terminal(chi, a))
            assert direct == predicted, "single frequency convolution coefficients"
            active += int(direct != (0, 0))
            total += 1
        assert active >= 2 if z else active == 0, "zero or missing angular response"
    assert total == 288
    print(total, "exact heat convolutions including the sign-changing law")


if __name__ == "__main__":
    test()
