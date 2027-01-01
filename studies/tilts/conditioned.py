# /// script
# requires-python = ">=3.12"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Two extra schedules at the central tilt. Global lower and finite upper bounds."""

from fractions import Fraction as F

from flint import arb as A
from flint import ctx

from check import score

ctx.prec = 128
G = A(377017273548) / 10**12
HIGH = A(377017273549) / 10**12
P = 2 / (1 + 2 * G)
CUT = F(1, 1024)
XMAX = F(49, 50)
YMAX = F(47, 50)
DISCOUNT = 2 ** (-G)


def ball(x):
    return A(x.numerator) / x.denominator


def M(x):
    return (x**P + (1 - x * x) ** (P / 2)) ** (1 / P)


def cost2(x, y):
    return x + y * ((1 - x * x) * (2 - y * y)).sqrt()


def cost1(x, y, t):
    z = (1 - t * t).sqrt()
    return (
        (1 - y * y).sqrt() * z
        + y * t
        + y * (1 - t * t - x * x).sqrt() * (x / z).atanh()
    )


def choose(x, y):
    # Trial dual parameter only. The four full-ball comparisons decide.
    x, y = ball(x), ball(y)
    a, b = A(0), A(1)
    for _ in range(40):
        t = (a + b) / 2
        h = 1 - x * x - t * t
        if not h > 0:
            b = t
            continue
        z = (1 - t * t).sqrt()
        change = (
            y
            - t * (1 - y * y).sqrt() / z
            - y * t * ((x / z).atanh() - x / z) / h.sqrt()
        )
        if change > 0:
            a = t
        else:
            b = t
    return a


def edges():
    x = ball(XMAX)
    y = ball(YMAX)
    assert 0 < G < 1 and 1 < P < 2 and 2 * x * x > 1 and 2 * y * y > 1
    assert y * (2 - y * y).sqrt() > M(y) * DISCOUNT
    # Cone at the other edge via a cover by 128 intervals in y.
    for i in range(128):
        a, b = A(i) / 128, A(i + 1) / 128
        upper = M(b) if 2 * b * b <= 1 else M(a) if 2 * a * a >= 1 else 2**G
        assert cost2(x, a) > DISCOUNT * M(x) * upper, "cone at high x"
    delta = ball(CUT)
    low = A(9) / 20
    high = A(9) / 10
    assert (1 - delta**2).sqrt() > DISCOUNT * (1 + delta) * max(M(low), M(high))
    assert delta ** (P - 1) < A(39) / 100, "axial gain"
    # If y is small, the minimum across the possible x is at one endpoint.
    for u in [low, high]:
        assert u * (1 - u * u / (1 - delta**2)).sqrt() > A(39) / 100
    assert low * (1 - delta**2 / (1 - high * high)).sqrt() > A(39) / 100


def bound():
    edges()
    stack = [(CUT, XMAX, CUT, YMAX, 0)]
    by1 = by2 = depth = 0
    while stack:
        l, h, v, w, k = stack.pop()
        a, b, c, d = map(ball, (l, h, v, w))
        assert k <= 34, ("conditioned global bound", l, v)
        depth = max(depth, k)
        Kx = ((b - a) / (1 - b * b).sqrt()) ** 2 / (1 - b * b).sqrt()
        Ky = ((d - c) / (1 - d * d).sqrt()) ** 2 / (1 - d * d).sqrt()
        error = (Kx + Ky) / 8
        corners = [
            (x, y, DISCOUNT * M(x) * M(y) + error) for x in [a, b] for y in [c, d]
        ]
        if all(cost2(x, y) > z for x, y, z in corners):
            by2 += 1
            continue
        mid = (l + h) / 2
        center = (v + w) / 2
        t = choose(mid, center)
        if (
            0 <= t
            and b * b + t * t < 1
            and all(cost1(x, y, t) > z for x, y, z in corners)
        ):
            by1 += 1
            continue
        stack.extend(
            (u, U, r, R, k + 1)
            for u, U in [(l, mid), (mid, h)]
            for r, R in [(v, center), (center, w)]
        )
    print(
        "Certified",
        by1,
        "first and",
        by2,
        "second rectangles to depth",
        depth,
        "central score >",
        G,
        flush=True,
    )


def build():
    n = 200000
    p = A(39864636) / 10**8
    q = A(2052259) / 10**7
    r = A(205669115) / 10**8
    e = A(93026665) / 10**9
    k = A(181228397) / 10**8
    slope = (e / k).sqrt()
    assert 0 < slope < 1
    # Unnormalized differences proportional to positive weights.
    u = A(1)
    coords = []
    norm = A(0)
    for i in range(n):
        v = A(n - i) / n
        w = slope * A(2 * (n - i) - 1) / (2 * n) if i < n - 1 else A(0)
        du = u - w
        weight = du / (k + v * v).sqrt()
        assert weight > 0 and du > 0
        coords.append((v, w, du, weight))
        norm += weight
        u = w
    assert u == 0 and norm > 0
    table = []
    for t in [A(19) / 40, A(1) / 2]:
        a = A(0)
        for v, w, du, weight in coords:
            opt = weight / norm
            upper = (r + v ** (1 / t)) ** t * (
                du ** (1 / (1 - t)) + e * opt ** (1 / (1 - t))
            ) ** (1 - t)
            lower = (e + w ** (1 / (1 - t))) ** (1 - t) / n
            a += upper + lower
        b = score(a, t, p, q, r, e)
        print("conditioned", t, a, b, flush=True)
        assert b < HIGH, "conditioned exponent"
        table.append(b)
    # Use the published short path at the new join and at 3/8.
    for t in [A(19) / 40, A(3) / 8]:
        a = A(0)
        u = A(1)
        for i in range(20):
            v = A(20 - i) / 20
            w = A(19 - i) / 100
            a += (u - w) * (1 + A(1) / 11) ** (1 - t) * (2 + v ** (1 / t)) ** t
            a += (A(1) / 11 + w ** (1 / (1 - t))) ** (1 - t) / 20
            u = w
        b = score(a, t, A(2) / 5, A(1) / 5, A(2), A(1) / 11)
        print("outer", t, b)
        assert b < HIGH, "conditioned exterior"
        table.append(b)
    caps = [376619466314646, 377017273548773, 375933549715411, 376017286253556]
    assert len(table) == len(caps)
    for a, c in zip(table, caps):
        assert a < A(c) / 10**15 < HIGH, "conditioned table"


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Do not disable assertions.")
    bound()
    build()
