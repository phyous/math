"""Cross-check the leading term without the even zeta formulas or a tabulated zeta(7)."""

import itertools
from decimal import Decimal as D
from decimal import localcontext


def arccot(n):
    return sum(D((-1) ** k) / ((2 * k + 1) * n ** (2 * k + 1)) for k in range(96))


def zeta(d):
    # Euler's transform of eta(d). The inner differences are moments
    # of a positive unit measure on [0,1], so the eta tail is <= 2^-192.
    row = [D(1) / j**d for j in range(1, 193)]
    eta = D(0)
    weight = D("0.5")
    while row:
        eta += row[0] * weight
        row = [a - b for a, b in itertools.pairwise(row)]
        weight /= 2
    return eta / (1 - D(2) ** (1 - d))


def coefficients(table):
    with localcontext() as ctx:
        ctx.prec = 110
        pi = 16 * arccot(5) - 4 * arccot(239)
        area = {1: D(2), 2: 2 * pi}
        for d in range(3, 9):
            area[d] = 2 * pi * area[d - 2] / (d - 2)
            if d in (4, 7, 8):
                # Integral of r^(d-2) (1-r)^2 over [0,1].
                radial = D(1) / (d - 1) - D(2) / d + D(1) / (d + 1)
                expected = area[d] * radial / zeta(d)
                assert abs(expected - table[d]) < D("1e-46"), (
                    "leading coefficient mismatch"
                )


def obstruction(d, m, scaled, coefficient, norm):
    # Scale of the third derivative bound via the rationalized shell gap.
    # The alternating vector attains the l_infinity operator norm.
    v = [-1, 1, -1, 1]
    for _ in range(3):
        v = [b - a for a, b in itertools.pairwise(v)]
    assert norm == v[0], "difference norm mismatch"
    ratio = (1 + D(1) / m).sqrt()
    reference = coefficient * d * (d * d - 1) / (216 * (ratio * (1 + ratio)) ** 3)
    assert abs(scaled - reference) < D("1e-45"), "scaled obstruction mismatch"


def boundary():
    # The obstruction alone contradicts O(u^(1/2-epsilon)) exactly for d>=7.
    for d in range(5, 9):
        powers = []
        for m in (255, 1023, 4095):
            left = 1 / D(m + 1).sqrt()
            right = 1 / D(m).sqrt()
            base = ((right - left) / 3) ** 3 * right ** (-d - 2)
            powers.append(base / right.sqrt())
        assert (powers[-1] > powers[0]) == (d >= 7), "threshold direction mismatch"
