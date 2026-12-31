# /// script
# requires-python = ">=3.12"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Check the secondary chart via interval Newton on the unfrozen (s,t)
formula. Include a 10^-6 entrywise perturbation for all deleted or additional
lines. python-flint 0.9.0."""

from flint import arb as B, ctx
from math import exp, log

ctx.prec = 90


def fun(s, t, z, e, ex=exp, c=log(2), a=1.1, d=2.83):
    z = z - e * t
    terms = [
        (s + t, 1, 1, 0, 1),
        (s - t, 1, -1, 0, 1),
        ((d * z - 2 * s) / a, -2 / a, -d * e / a, -c * e, a * ex((z - 1) * c)),
    ]
    X = Y = U = V = W = 0
    for f, i, j, l, b in terms:
        A = b * ex(-f * f / 2)
        x = -f * i
        y = l - f * j
        X += A * x
        Y += A * y
        U += A * (x * x - i * i)
        V += A * (x * y - i * j)
        W += A * (y * y - j * j)
    return X, Y, U, V, W


def step(guess, z, e):
    s, t = guess
    if s > 0.7 and t == 0:
        lo, hi = (z * 2.83 - 1.1 * 0.995) / 2, 0.995
        for i in range(40):
            mid = (lo + hi) / 2
            if fun(mid, 0, z, 0)[0] > 0:
                lo = mid
            else:
                hi = mid
        s = lo
    for k in range(14):
        x, y, u, v, w = fun(s, t, z, e)
        det = u * w - v * v
        s -= (w * x - v * y) / det
        t -= (u * y - v * x) / det
    assert u < 0 and det > 0, (guess, z, e, s, t)
    return s, t, w / det, -v / det, u / det


def test(z, zr, e, er, guess):
    s, t, a, b, c = step(guess, z, e)
    p, q = B(z, zr), B(e, er)

    def f(x, y):
        return fun(x, y, p, q, B.exp, B(2).log(), B("1.1"), B("2.83"))

    err = B(0, "0.000001")
    x, y, *_ = f(B(s), B(t))
    x += err
    y += err
    g, h = abs(a * x + b * y), abs(b * x + c * y)
    for rad in (0.0002, 0.0005, 0.001, 0.002, 0.004, 0.008):
        S, T = B(s, rad), B(t, rad)
        _, _, u, v, w = f(S, T)
        u += err
        v += err
        w += err
        if not (u < 0 and u * w > v * v):
            continue
        l = abs(1 - a * u - b * v) + abs(a * v + b * w)
        r = abs(b * u + c * v) + abs(1 - b * v - c * w)
        if g + l * rad < rad and h + r * rad < rad:
            assert (
                abs(S + T) < 3
                and abs(S - T) < 3
                and abs((B("2.83") * (p - q * T) - 2 * S) / B("1.1")) < 3
            )
            return (s, t, rad)


def check(z, zr, e, er, k=0):
    roots = []
    for guess in [(z * 2.83 / 3.1, 0), (0.2, 0), (1.28, 1.22), (1.28, -1.22)]:
        root = test(z, zr, e, er, guess)
        if root is None:
            assert k < 22, (z, zr, e, er, guess)
            if zr > er or k % 3:
                return sum(check(z + i * zr / 2, zr / 2, e, er, k + 1) for i in [-1, 1])
            return sum(check(z, zr, e + i * er / 2, er / 2, k + 1) for i in [-1, 1])
        s, t, r = root
        assert all(
            (abs(B(s) - B(u)) > B(r) + B(r1) or abs(B(t) - B(v)) > B(r) + B(r1))
            for u, v, r1 in roots
        )
        roots.append(root)
    return 1


print("rectangles", check(1, 1 / 32, 1 / 32768, 1 / 32768))
