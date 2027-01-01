"""Rational tests of the spherical angular cost and the travel-time jump.

Use s>=0 and radius 1+s, interpolated positively outside the test band.
All arcs lie on a meridian shorter than pi. Compute the minimum over three
successive arcs by eliminating the two internal angular positions.
"""

from fractions import Fraction as F
from itertools import combinations, pairwise


def integrate_inverse_square(a, b):
    # Integral of (1+s)^(-2) on [a,b]
    return F(1, 1 + a) - F(1, 1 + b)


def test_arcs(t, angle):
    resist = [integrate_inverse_square(a, b) for a, b in pairwise(t)]
    w, x, y = [1 / r for r in resist]
    # Solve the two interior Euler equations of the quadratic action.
    det = (w + x) * (x + y) - x**2
    assert det > 0
    b = x * y * angle / det
    c = (w + x) * y * angle / det

    def action(i, j):
        return w * i**2 + x * (j - i) ** 2 + y * (angle - j) ** 2

    closed = angle**2 / integrate_inverse_square(t[0], t[-1])
    assert action(b, c) == closed
    assert w * b == x * (c - b) == y * (angle - c)
    # Any other intermediate positions increase the minimum by the action
    # of the difference with its endpoints fixed at zero.
    for db, dc in [(F(1, 99), F(-1, 91)), (F(-1, 80), F(-1, 80)), (0, F(1, 40))]:
        gap = action(b + db, c + dc) - closed
        assert gap == w * db**2 + x * (dc - db) ** 2 + y * dc**2
        assert gap > 0
    widths = [j - i for i, j in pairwise(t)]
    costs = [w * b**2, x * (c - b) ** 2, y * (angle - c) ** 2]
    for speed in [0, F(1, 7), F(7, 2)]:
        budget = [(a + h * speed**2) / 2 for a, h in zip(costs, widths)]
        tau = sum(widths) * speed
        assert tau**2 == sum(widths) * (2 * sum(budget) - closed)
        assert (speed == 0) == (sum(budget) == closed / 2)
        if angle > 0:
            # Below the threshold even the cheapest angular path fails.
            assert 2 * (closed / 3) - action(b, c) < 0
    # Same angle history, varied proper speed.
    rates = [F(1, 4), F(7, 4), F(1, 2)]
    tau = sum(h * r for h, r in zip(widths, rates))
    remaining = sum(h * r**2 for h, r in zip(widths, rates))
    assert tau**2 < sum(widths) * remaining
    assert sum(widths) * remaining - tau**2 == sum(
        widths[i] * widths[j] * (rates[i] - rates[j]) ** 2
        for i, j in combinations(range(3), 2)
    )


def main():
    cases = 0
    for t in combinations(range(11), 4):
        for angle in (F(0), F(1, 10), F(1), F(5, 2)):
            test_arcs(t, angle)
            cases += 1
    print(cases, "spherical tests, three detours and four speed profiles each")
    count = 0
    for u in [F(1, 2), F(1, 8), F(1, 32), F(1, 10**12)]:
        for target in [F(2**i) for i in range(51)]:
            elapsed = target**2 / (2 * u)
            speed = 2 * u / target
            assert elapsed * speed == target and elapsed * speed**2 == 2 * u
            assert (elapsed / 2) * (2 * u) < target**2
            count += 1
    print(count, "constant-angle probes, including very small transverse distances")


if __name__ == "__main__":
    main()
