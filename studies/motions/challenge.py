"""Independent torus contraction with many action constraints.

Use one spare complex plane. All angular frequencies in it are integers.
An irrational set of squared radii need not have a common period.
"""

from fractions import Fraction as Q
from math import floor, fsum, pi, sqrt
from random import Random


def test(radii, n, rng):
    # Each r in radii is an initial squared radius. We work exactly with
    # rational data, including approximants to irrational squared radii.
    turns = [(n * r).numerator // (n * r).denominator for r in radii]
    assert min(turns) > 0
    for j in range(1, 24):
        u = Q(j, 24)
        # The added radius is s/sqrt(n), s=(1-1/n)t.
        s = (1 - Q(1, n)) * u
        rho = s * s / n
        base = [r - m * rho for r, m in zip(radii, turns)]
        assert all(x > 0 for x in base)
        # Test all action integrals and random angular combinations.
        assert [x + m * rho for x, m in zip(base, turns)] == radii
        action = [rng.randint(-200, 200) for _ in turns]
        dtheta = sum(a * m for a, m in zip(action, turns))
        original = sum(a * r for a, r in zip(action, radii))
        new = sum(a * r for a, r in zip(action, base)) + dtheta * rho
        assert new == original
        # Mixed component in the two-form on time times the torus.
        drho = 2 * s * (1 - Q(1, n)) / n
        assert sum(-m * drho * a for m, a in zip(turns, action)) + drho * dtheta == 0
    end = (1 - Q(1, n)) ** 2 / n
    terminal = sum(r - m * end for r, m in zip(radii, turns)) + end
    assert terminal < (1 + len(radii) + 2 * sum(radii)) / n
    # Leaving every base radius zero would normally lose the actions.
    assert any(r != m * end for r, m in zip(radii, turns))
    return terminal


def winding():
    # Direct numerical quadrature of the action on several angular cycles,
    # measuring oriented areas of polygons in all planes.
    from math import sin

    initial = [pi / 2, sqrt(2), sqrt(3), 2.15]
    n = 79
    turns = [floor(n * r) for r in initial]
    limit = 0.0
    for i in range(1, 5):
        for j in range(4):
            rho = (i / 4 * (1 - 1 / n)) ** 2 / n
            a = initial[j] - turns[j] * rho

            # Richardson extrapolation of inscribed polygon areas.
            def area(k, base=a, wind=turns[j], size=rho):
                return k * (base * sin(2 * pi / k) + size * sin(2 * pi * wind / k)) / 2

            coarse = fsum((4 * area(40000), -area(20000))) / 3
            approx = fsum((4 * area(80000), -area(40000))) / 3
            assert abs(approx - pi * initial[j]) < abs(coarse - pi * initial[j]) / 14
            limit = max(limit, abs(approx - pi * initial[j]))
    print("Max action discrepancy", limit)
    assert limit < 1e-7


if __name__ == "__main__":
    rng = Random(331)
    for i in range(60):
        x = [Q(rng.randint(20, 2000), 100) for _ in range(2 + i % 10)]
        areas = [test(x, n, rng) for n in (100, 10**4, 10**6)]
        assert areas[0] > areas[1] > areas[2]
    print("180 contractions, 4140 time slices")
    winding()
