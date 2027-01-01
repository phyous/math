"""Exact checks for the null cap -2du ds + h_s. No field equation is tested.

Use s as parameter. Test arbitrary broken paths in an angular chart carrying
h_s(v,v) = (v_x + s v_y)^2 + v_y^2 on a compact inner patch. Such a patch
can be embedded in S^2 and the metric blended to a round metric outside it.
For any finite family of the paths only a bounded chart region is needed.
We integrate exact polynomial energies, also solving a fixed-endpoint model
via the inverse metric. The latter comparison stays within the flat patch.
"""

from fractions import Fraction as F
from itertools import pairwise, product
from random import Random


def moments(left, right):
    """Integrals of 1, s, s²."""
    return tuple(F(right**k - left**k, k) for k in (1, 2, 3))


def inverse_integral(left, right):
    """Three entries of the symmetric matrix B = integral h_s^{-1} ds."""
    l, m, n = moments(left, right)
    return l + n, -m, l


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def apply(b, v):
    f, g, h = b
    x, y = v
    return f * x + g * y, g * x + h * y


def solve(b, v):
    f, g, h = b
    det = f * h - g * g
    assert det > 0
    return apply((h / det, -g / det, f / det), v)


def energy(left, right, v):
    l, m, n = moments(left, right)
    x, y = v
    return l * (x * x + y * y) + 2 * m * x * y + n * y * y


def check(knots, velocities, speeds):
    """Take u'(s)=(h_s(v,v)+c²)/2, c>=0 the local proper speed."""
    n = len(velocities)
    assert len(knots) == n + 1 and len(speeds) == n
    w = [b - a for a, b in pairwise(knots)]
    span = knots[-1] - knots[0]
    assert min(w) > 0 and min(speeds) >= 0
    costs = [energy(a, b, v) for a, b, v in zip(knots, knots[1:], velocities)]
    E = sum(costs)
    dx = tuple(sum(t * v[i] for t, v in zip(w, velocities)) for i in range(2))
    du = sum((e + t * c * c) / 2 for t, e, c in zip(w, costs, speeds))
    tau = sum(t * c for t, c in zip(w, speeds))
    gap = span * (2 * du - E) - tau * tau
    assert gap == sum(
        w[i] * w[j] * (speeds[i] - speeds[j]) ** 2 for i in range(n) for j in range(i)
    )
    assert gap >= 0 and (gap == 0) == (len(set(speeds)) == 1)

    # Freeze this angular path and the endpoints. Construct the maximizer
    # with constant residual c². All lengths below are compared as squares.
    c2 = (2 * du - E) / span
    new_du = [(e + t * c2) / 2 for t, e in zip(w, costs)]
    assert min(new_du) >= 0 and sum(new_du) == du
    assert all(2 * d - e == t * c2 for d, e, t in zip(new_du, costs, w))
    assert span**2 * c2 == tau * tau + gap

    # Independent endpoint optimization. For p = B^{-1}dx the minimizing
    # motion is v*(s)=h_s^{-1} p. Check its displacement and integrate
    # h_s(v-v*,v-v*) directly, without the integrated matrix shortcut.
    p = solve(inverse_integral(knots[0], knots[-1]), dx)
    X, Y = p
    recovered = [F(0), F(0)]
    gain = F(0)
    for a, b, (x, y) in zip(knots, knots[1:], velocities):
        l, m, r = moments(a, b)
        recovered[0] += (l + r) * X - m * Y
        recovered[1] += -m * X + l * Y
        # In the coframe (dx+s dy, dy), residuals are
        # (x-X+s y, y-Y+s X).
        gain += (
            l * ((x - X) ** 2 + (y - Y) ** 2)
            + 2 * m * ((x - X) * y + (y - Y) * X)
            + r * (y * y + X * X)
        )
    assert tuple(recovered) == dx
    assert gain == E - dot(p, dx) and gain >= 0
    assert span * (2 * du - dot(p, dx)) == tau * tau + gap + span * gain
    return gap > 0, gain > 0, bool(tau), c2 == 0


def run():
    stats = [0] * 4
    total = 0

    def one(knots, velocities, speeds):
        nonlocal total
        total += 1
        for i, flag in enumerate(check(knots, velocities, speeds)):
            stats[i] += int(flag)

    vs = list(product((-1, 0, 2), repeat=2))
    for velocities in product(vs, repeat=2):
        for speeds in product((0, F(2, 3), 1, 7), repeat=2):
            one((F(-7, 3), F(-1, 4), F(5, 3)), velocities, speeds)

    rng = Random(101)

    def signed():
        return F(rng.randrange(-15, 16), rng.randrange(1, 10))

    for _ in range(512):
        n = rng.randrange(2, 10)
        knots = [signed()]
        for _ in range(n):
            knots.append(knots[-1] + abs(signed()) + F(1, 100))
        velocities = [(signed(), signed()) for _ in range(n)]
        speeds = [abs(signed()) for _ in range(n)]
        one(knots, velocities, speeds)
        one(knots, velocities, [F(1, 3)] * n)

    assert total == 2320 and all(stats)
    print(
        total,
        "paths,",
        stats[0],
        "strict length gaps,",
        stats[1],
        "angular improvements,",
        stats[2],
        "positive lengths,",
        stats[3],
        "null cases",
    )
    # Fixed post endpoint u=1/2,s=0. From u=0,s=-m² at the same angle
    # the straight segment has length m. A single fixed starting event
    # still has a finite bound. Probe arbitrarily separated scales.
    for k in range(41):
        m = 2**k
        c = F(1, m)
        assert m**2 * c**2 / 2 == F(1, 2)
        assert m**2 * c == m
        assert check((-F(m**2), F(0)), [(0, 0)], [c]) == (False, False, True, False)
    print("41 fixed-angle endpoint tests through length 2^40 passed")


if __name__ == "__main__":
    run()
