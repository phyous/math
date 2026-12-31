"""Exact rational audits for two-gap and unrestricted age schedules.

Python 3.11+. Only the standard library is required. No simulation or data files.
"""

from fractions import Fraction as F
from itertools import combinations, pairwise, product
from math import prod


def loss(g, p, r):
    return p + (1 - p) * r**g


def direct(word, p, r):
    """Advance the two age moments one physical slot at a time.

    Start immediately after an attempt. Good-state weighted age is then
    zero. Recover the remaining moment by solving an affine fixed point.
    This method never computes a multi-slot transition or a gap recursion.
    """
    bb, gb = p + (1 - p) * r, p * (1 - r)
    assert 0 < bb < 1 and 0 < gb < 1

    def tour(bad):
        good = area = F(0)
        for lag in word:
            for step in range(1, lag + 1):
                b = bb * bad + gb * good + p
                g = (1 - bb) * bad + (1 - gb) * good + (1 - p)
                bad, good = b, (0 if step == lag else g)
                area += bad + good
        return bad, area

    y0, _ = tour(0)
    y1, _ = tour(1)
    start = y0 / (1 - y1 + y0)
    finish, area = tour(start)
    assert start == finish
    return area / sum(word)


def gap(word, p, r):
    """Periodic conditional-age recursion."""
    z, scale, area = 0, 1, 0
    for g in word:
        h = loss(g, p, r)
        z, scale = g + h * z, h * scale
    x = initial = z / (1 - scale)
    for g in word:
        area += p * x * g + g * (g - 1) // 2
        x = g + loss(g, p, r) * x
    assert x == initial
    return area / sum(word)


def optimum(a, b, p, r, fraction_long):
    """Mean and both price endpoints. Interior rates, unequal failure returns."""
    u = fraction_long
    s, m = u.numerator, u.denominator
    assert 0 < s < m
    A, B = loss(a, p, r), loss(b, p, r)
    d, mu = b - a, a + (b - a) * u
    Q, v = A ** (m - s) * B**s, B / A
    assert a < b and 0 < A < 1 and 0 < B < 1 and B != A
    D, C = d / (A - B), (a * (1 - B) - b * (1 - A)) / (A - B)
    H = low = high = F(0)
    for j in range(m):
        k, f = divmod(j * s, m)
        V = A ** (j - k) * B**k
        # Sum the interpolation series and the two gradients in each
        # residue class modulo m. Only multiples of m have a jump.
        H += V * (1 + F(f, m) * (v - 1)) / (1 - Q)
        slope = V * (v - 1) * (j / (1 - Q) + m * Q / (1 - Q) ** 2)
        high += slope
        low += slope if j else slope / v
    f = ((1 - u) * a * a + u * b * b) / 2 + p * (D * (mu + C) + C * C * H)
    endpoints = [
        mu / d * (F(b * b - a * a, 2) + p * (D * d + C * C * grad)) - f for grad in (low, high)
    ]
    delta = b * (1 - A) - a * (1 - B)
    width = p * delta**2 * m * mu * Q / (d * A * B * (1 - Q) ** 2)
    assert endpoints[1] - endpoints[0] == width
    return f / mu - F(1, 2), *endpoints


def mechanical(a, b, s, m):
    return tuple(a + (b - a) * ((j + 1) * s // m - j * s // m) for j in range(m))


def balanced(w):
    """Definition using direct window sums, independent of the construction."""
    h = w + w
    for k in range(2, len(w)):
        d = [sum(h[i : i + k]) for i in range(len(w))]
        if max(d) - min(d) > max(w) - min(w):
            return False
    return True


def binary():
    tested = knots = ties = 0
    for a, b, p, r in [
        (1, 2, F(1, 2), F(-4, 5)),
        (2, 7, F(1, 3), F(2, 3)),
        (2, 3, F(1, 2), F(-1, 2)),  # order-indifferent
        (3, 4, F(2, 3), F(-1, 4)),
    ]:
        previous_right = None
        flat = b * (1 - loss(a, p, r)) == a * (1 - loss(b, p, r))
        abscissae = sorted({F(s, m) for m in range(2, 11) for s in range(1, m)})
        for u in abscissae:
            j, left, right = optimum(a, b, p, r, u)
            w = mechanical(a, b, u.numerator, u.denominator)
            assert direct(w, p, r) == gap(w, p, r) == j
            assert (left == right) == flat and left <= right
            if previous_right is not None:
                assert left >= previous_right
            previous_right = right
            knots += 1
        for m in range(2, 10):
            best = {u: optimum(a, b, p, r, u)[0] for u in {F(s, m) for s in range(1, m)}}
            for w in product((a, b), repeat=m):
                if min(w) == max(w):
                    continue
                j = best[F(w.count(b), m)]
                age = gap(w, p, r)
                assert age >= j and (age == j) == (flat or balanced(w))
                if m <= 6:
                    assert direct(w, p, r) == age
                tested += 1
                if flat and not balanced(w):
                    ties += 1
    print("Two-gap words:", tested, "price intervals:", knots, "flat unbalanced ties:", ties)


def support(a, p, r):
    """Sufficient charge interval with completely unrestricted gap sizes."""
    h = loss(a, p, r)
    c = a / (1 - h)
    eps = (1 - p) / (2 * (1 + p))
    f = F(a * a, 2) + p * c * a
    dlo = a + 2 * p * c - p * c * c * (loss(a - 1, p, r) - h) - eps
    dhi = a + 2 * p * c - p * c * c * (h - loss(a + 1, p, r)) + eps
    return a * dlo - f, a * dhi - f


def unrestricted():
    count = 0
    # All binary transmission patterns through eleven slots rotated to start
    # with an attempt. No interval restriction is imposed in this search.
    for p, r in [(F(1, 2), F(1, 2)), (F(1, 4), F(4, 5)), (F(4, 5), F(0))]:
        baselines = [(a, direct((a,), p, r), support(a, p, r)) for a in range(2, 6)]
        for n in range(1, 12):
            for m in range(1, n + 1):
                for cuts in combinations(range(1, n), m - 1):
                    w = tuple(y - x for x, y in zip((0,) + cuts, cuts + (n,)))
                    j = gap(w, p, r)
                    for a, base, interval in baselines:
                        for charge in interval:
                            assert j + F(m, n) * charge >= base + charge / a
                    count += 1
    print("Unrestricted words:", count, "price comparisons:", count * 8)


def tail(w, t, p, r):
    slots, n, tries = 0, sum(w), set()
    for g in w:
        tries.add(slots)
        slots += g
    result = F(0)
    for start in range(n):
        seen = [k for k in range(start, start + t) if k % n in tries]
        result += p * prod(loss(y - x, p, r) for x, y in pairwise(seen)) if seen else 1
    return result / n


if __name__ == "__main__":
    binary()
    unrestricted()
    P, R = F(1, 2), F(-4, 5)
    X, L, U = optimum(1, 2, P, R, F(1, 2))
    Y = direct((1,) * 10 + (2,) * 10, P, R)
    assert X == direct((1, 2), P, R)
    print("Balanced vs grouped ages:", X, float(X), float(Y), "reduction", float(1 - X / Y))
    print("Two-gap price interval:", L, U, "width", U - L)
    print("Unrestricted interval:", support(2, P, P))
    w1, w2 = (1, 2), (1, 1, 2, 2)
    assert direct(w1, P, P) < direct(w2, P, P)
    assert tail(w1, 4, P, P) == F(9, 32) > tail(w2, 4, P, P) == F(53, 192)
    print(
        "Mean can win and tail lose:",
        direct(w1, P, P),
        direct(w2, P, P),
        tail(w1, 4, P, P),
        tail(w2, 4, P, P),
    )
