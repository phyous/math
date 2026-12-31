"""Rational certificate for the fourth-power single-feature pricing formula."""

from fractions import Fraction
from functools import lru_cache
from math import isqrt

R = 1 << 26
D = R**4


def certificate(T, W):
    # Test W/D <= B_4(T/R), via a globally positive quartic in the overshoot y.
    a = T**4
    h = (R - T) ** 4 - a
    if a * D - W * h < 0:
        return False
    c = 2 * isqrt(a * D - W * h) - 6 * W
    m = c * D - 6 * W * W
    if m <= 0:
        return False

    def derivative(Y):
        return ((4 * D * Y - 12 * W * R) * Y + 2 * c * R * R) * Y - 4 * W * R**3

    # Find a useful rational tangency point. The final test is global on the real line.
    lo = 0
    hi = 3 * R
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if derivative(mid) > 0:
            hi = mid
        else:
            lo = mid
    Y = lo
    val = (((D * Y - 4 * W * R) * Y + c * R * R) * Y - 4 * W * R**3) * Y + (a - W) * D
    return 4 * m * val >= R**2 * derivative(Y) ** 2


@lru_cache(None)
def envelope(T):
    if T == 0:
        return 0
    lo = 0
    hi = T**4 + 1
    for _ in range(34):
        mid = (lo + hi) // 2
        if certificate(T, mid):
            lo = mid
        else:
            hi = mid
    assert certificate(T, lo)
    return lo


def verify(upper):
    cells = [(0, R // 2)]
    done = 0
    smallest = R
    while cells:
        a, b = cells.pop()
        lb = envelope(a) + envelope(R - b)
        if lb * upper.numerator >= D * upper.denominator:
            done += 1
            smallest = min(smallest, b - a)
        else:
            assert b - a > 1, (a / R, b / R, D / lb)
            c = (a + b) // 2
            cells.extend([(a, c), (c, b)])
    print(
        f"Upper price {1 + float(upper)} certified by {done} intervals; finest grid {R // smallest}"
    )


def witness(t, r, y, p):
    return ((1 + r) * (t**p + r * y**p)) / ((1 - t) ** p - t**p + r * ((1 + y) ** p - y**p))


def lower():
    y = Fraction(31, 125)
    c = 1 / (2 * witness(Fraction(1, 2), Fraction(65, 16), y, 4))
    print("Lower price", 1 + c, float(1 + c))
    assert c > Fraction(124802, 10000)


def finite_example():
    d = 5
    low = [tuple(2 if i == j else -1 for j in range(d)) for i in range(d)]
    points = low + [tuple(4 - z for z in x) for x in low]
    # Add the two constant anchors, each of weight K.
    K = 10**42

    def cost(x, a):
        return sum((z - a) ** 4 for z in x)

    ref = sum(min(cost(x, 0), cost(x, 4)) for x in points)
    prices = []
    for j in range(d):
        for pivot in sorted({x[j] for x in points} | {0, 4})[:-1]:
            if pivot < 0 or pivot >= 4:
                # Same leaf contains both anchors.
                assert K * 2**4 > 30000
                continue
            prices.append(sum(cost(x, 0 if x[j] <= pivot else 4) for x in points))
    # Any fit below the trivial upper bound forces each leaf center close
    # to its own anchor. Bound the change in the remaining loss by the MVT.
    u = Fraction(1, 10**9)
    assert min(prices) < K * u**4 and ref == 200
    floor = (min(prices) - len(points) * d * 4 * 6**3 * u) / ref
    assert floor > Fraction(1347999, 100000)
    print("Five-coordinate anchored example, refitted price above", float(floor))


if __name__ == "__main__":
    lower()
    finite_example()
    verify(Fraction(124803, 10000))
