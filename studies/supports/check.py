"""Independent load-polytope checks of the guaranteed radii."""

from fractions import Fraction
from itertools import combinations
from math import cos, hypot, log, pi, radians, sin, sqrt
from random import Random
from statistics import pvariance


def wedge(a, b):
    return a[0] * b[1] - a[1] * b[0]


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def hull_edges(points):
    s = sorted(set(points))

    def lower(seq):
        chain = []
        for z in seq:
            while len(chain) >= 2 and wedge(sub(chain[-1], chain[-2]), sub(z, chain[-1])) <= 0:
                chain.pop()
            chain.append(z)
        return chain[:-1]

    ring = lower(s) + lower(s[::-1])
    assert len(ring) >= 2
    return list(zip(ring, ring[1:] + ring[:1]))


def all_hulls(points, f, k):
    for survivors in combinations(points, len(points) - f):
        yield hull_edges(
            [
                (sum(x for x, _ in rows), sum(y for _, y in rows))
                for rows in combinations(survivors, k)
            ]
        )


def exact_hexagon():
    # After averaging pairs (A,B) means (A/4, B sqrt(3)/4).
    case = [(2, 0), (1, 1), (-1, 1), (-2, 0), (-1, -1), (1, -1)]

    def square(a, b):
        x, y = sub(a, b)
        return Fraction(3 * wedge(a, b) ** 2, 16 * (x * x + 3 * y * y))

    radii = []
    for hull in all_hulls(case, 1, 2):
        assert all(wedge(a, b) > 0 for a, b in hull)
        radii.append(min(square(a, b) for a, b in hull))
    assert radii == [Fraction(3, 16)] * 6
    for hull in all_hulls(case, 2, 2):
        assert min(wedge(a, b) for a, b in hull) >= 0
    assert any(min(wedge(a, b) for a, b in hull) == 0 for hull in all_hulls(case, 2, 2))
    print("Hexagon squared radii at one and two unavailable contacts: 3/16, 0 (exact)")


def margin(angles, f, k):
    vertices = [(cos(x), sin(x)) for x in angles]
    return min(
        wedge(a, b) / hypot(*sub(a, b)) / k for hull in all_hulls(vertices, f, k) for a, b in hull
    )


def laid_out(n):
    return [2 * pi * i / n for i in range(n)]


def forced(angles, target, delta):
    # Move the contacts as far around the rim from target as possible.
    ans = []
    for x in angles:
        a = (x - target + pi) % (2 * pi) - pi
        ans.append(target + (-1 if a < 0 else 1) * min(pi, abs(a) + delta))
    return ans


def theorem(n, f, k, delta):
    h = pi / n
    return sum(cos((f + k - 2 * ((j + 1) // 2)) * h + delta) for j in range(k)) / k


def check_regular():
    rng = Random(820)
    for n, f, k, degrees in [
        (8, 2, 2, 0),
        (8, 2, 2, 5),
        (5, 1, 2, 9),
        (11, 3, 2, 10),
        (16, 1, 3, 0),
        (18, 1, 3, 3),
        (16, 0, 4, 0),
    ]:
        delta = radians(degrees)
        goal = theorem(n, f, k, delta)
        angles = laid_out(n)
        exact = margin(forced(angles, (f + k) * pi / n, delta), f, k)
        assert abs(goal - exact) < 2e-12
        for _ in range(10):
            x = [a + rng.uniform(-delta, delta) for a in angles]
            assert margin(x, f, k) >= goal - 2e-12
        print(f"n={n}, f={f}, k={k}, error={degrees} degrees, margin={exact:.9f}")
    assert abs(theorem(8, 2, 2, 0) - sqrt(2) / 4) < 1e-15


def check_nonuniform():
    rng = Random(9203)
    eligible = 0
    for n, f, degrees in [(8, 2, 0), (8, 2, 4), (7, 1, 10), (9, 3, 3)]:
        for _ in range(32):
            angles = sorted([x + rng.uniform(-2, 2) / n for x in laid_out(n)])
            y = angles + [x + 2 * pi for x in angles]
            delta = radians(degrees)
            # These n physical realizations suffice for an upper bound on the guarantee.
            margin_upper = min(
                margin(forced(angles, (y[i] + y[i + f + 2]) / 2, delta), f, 2) for i in range(n)
            )
            if margin_upper > 0:
                eligible += 1
                rhs = sum(pvariance(y[i + l] - y[i] for i in range(n)) for l in [1, f + 1]) / 8
                assert log(theorem(n, f, 2, delta) / margin_upper) + 2e-12 >= rhs > 0
    assert eligible > 40
    print(
        f"Nonuniform placements: all {eligible} positive upper bounds passed both variance penalties"
    )


def fractional_hull(angles, f, beta):
    # Full pairs plus one partially loaded contact, using integer weights.
    pts = [(cos(x), sin(x)) for x in angles]
    b = beta.numerator
    t = beta.denominator
    assert 2 * b < t < 3 * b

    def make(s):
        for x, y in combinations(s, 2):
            for z in s:
                if z not in (x, y):
                    yield tuple(b * (x[i] + y[i]) + (t - 2 * b) * z[i] for i in (0, 1))

    return min(
        wedge(a, c) / hypot(*sub(a, c)) / t
        for kept in combinations(pts, len(pts) - f)
        for a, c in hull_edges(make(kept))
    )


def fractional():
    n, f = 16, 1
    h = pi / n
    for beta in [Fraction(17, 50), Fraction(2, 5), Fraction(12, 25)]:
        # Compare the two possible normal directions for k=3.
        formulas = [
            2 * beta * cos(2 * h) + (1 - 2 * beta) * cos(4 * h),
            beta * cos(h) + (1 - beta) * cos(3 * h),
        ]
        exact = fractional_hull(laid_out(n), f, beta)
        assert abs(min(formulas) - exact) < 2e-12
        print(
            f"Cap {beta} and one unavailable support: margin={exact:.9f}, worst axis {(4 - formulas.index(min(formulas)))} pi/16"
        )


if __name__ == "__main__":
    exact_hexagon()
    check_regular()
    check_nonuniform()
    fractional()
