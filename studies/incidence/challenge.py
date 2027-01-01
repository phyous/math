"""Independent rank, orientation, and finite-difference checks for Section 8."""

from fractions import Fraction as F
from itertools import pairwise, product
from math import comb


def differences(vals):
    out = []
    while vals:
        out.append(vals[0])
        vals = [b - a for a, b in pairwise(vals)]
    return out


def rank(m, n):
    # Sum by independent reverse ranks. Include single-column comparisons.
    for same in (True, False):
        if (n if same else m) <= 1:
            continue
        units = 0
        laterrows = latercols = 0
        denom = (n if same else m) - 1
        for i, j in product(range(m), range(n)):
            wt = j if same else i
            units += wt
            laterrows += wt * i
            latercols += wt * j
        assert 2 * units == denom * m * n
        er = F(laterrows, denom * m * n)
        ec = F(latercols, denom * m * n)
        assert er == (F(m - 1, 4) if same else F(2 * m - 1, 6))
        assert ec == (F(2 * n - 1, 6) if same else F(n - 1, 4))
        d = 11 + m + n + m * n
        U = 5 * d**3
        for z in (F(1, 3), F(1, 2), F(1)):
            W = n * (1 - z) ** 2 * (U + 1) ** 2 / 4 + z * (U + 1) * (U + n)
            Q0 = F((U + 1) ** 2, 4)
            assert er * W + ec * Q0 <= F(2 * m - 1, 6) * W + F(n - 1, 4) * Q0
            C = (
                F(U * (U + 1), 2)
                + F(2 * m - 1, 3) * W
                + F(n - 1, 2) * Q0
                + n * z * (U + 1) * U
            )
            assert (C + 1) / U**2 < leading(m, n, z) + F(1, 120)


def leading(m, n, z):
    return (
        F(1, 2)
        + F((2 * m - 1) * n, 12) * (1 - z) ** 2
        + F(n - 1, 8)
        + F(2 * m + 3 * n - 1, 3) * z
    )


def gap(n, y, z=None):
    m = n + y
    z = (F(1, 3) if n == 3 else F(1, 2)) if z is None else z
    d = 11 + m + n + m * n
    price = 1600 * (leading(m, n, z) + F(1, 120)) * ((m * n) ** 2 + 2)
    val = (F(512, 5) * d**3 - price) / 1600
    return val


def newton(shift):
    a = [differences([gap(shift + x, y) for y in range(4)]) for x in range(7)]
    return [differences(list(row)) for row in zip(*a)]


def main():
    minima = [
        1000 * min(differences([gap(n, y) for y in range(4)])) for n in range(1, 13)
    ]
    assert minima == [
        822,
        368,
        576,
        0,
        1694,
        5712,
        12858,
        23936,
        39750,
        61104,
        88802,
        123648,
    ]
    table = newton(13)
    assert min(map(min, table)) >= 0
    print("6000 x Newton coefficients")
    for row in table:
        assert all((6000 * x).denominator == 1 for x in row)
        print(*[int(6000 * x) for x in row])
    for x, y in product((0, 1, 7, 11, 50, 10**8), repeat=2):
        assert gap(13 + x, y) == sum(
            a * comb(x, i) * comb(y, j)
            for j, row in enumerate(table)
            for i, a in enumerate(row)
        )
    for m in range(1, 40):
        for n in range(1, m + 1):
            rank(m, n)
    assert gap(3, 10000, F(1, 2)) < 0  # no adjustment for the three-column case
    assert gap(10000, 3 - 10000) < 0  # no orientation change
    assert gap(4, 10**8) > 0 and differences([gap(4, y) for y in range(4)])[-1] == 0
    print(
        "780 shapes; both false simplifications rejected; the four-column limit is tight."
    )


if __name__ == "__main__":
    main()
