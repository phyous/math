"""Bounds for the covariance test. No inputs, network or third-party packages.
The first test proves bounds for a one-dimensional optimization by rational
interval arithmetic. The second compares the angular and volume expressions
on boxes. The latter is a floating-point check, not a certificate."""

from fractions import Fraction as F
from math import cos, pi, sqrt, isqrt, fsum


def root(x):
    # Lower and upper bounds on sqrt(x), x nonnegative.
    n = 10**18
    k = isqrt((x.numerator * n * n) // x.denominator)
    return F(k, n), F(k + 1, n)


def s2(t, L):
    return L * L * t * t / (1 + (L * L - 1) * t * t)


def tails(a, L):
    x = sqrt(s2(a, L))
    y = sqrt(s2(a + 2 / 3, L))
    return 1 - (x**3 + (1 - y) * (1 + y + y * y)) / (x + 1 - y)


def seed(L, maximize):
    # Floating heuristic only. All claims are checked independently below.
    grid = [i / 3000 for i in range(1001)]
    sign = 1 if maximize else -1
    target = lambda a: sign * tails(a, float(L))
    a = max(grid, key=target)
    lo = max(0.0, a - 1 / 3000)
    hi = min(1 / 3, a + 1 / 3000)
    for _ in range(78):
        u, v = (2 * lo + hi) / 3, (lo + 2 * hi) / 3
        if target(u) < target(v):
            lo = u
        else:
            hi = v
    return min(F(1, 3), max(F(0), F((lo + hi) / 2).limit_denominator(10**12)))


def poly(x, c):
    return x**3 - (1 - c) * x


def poly_bounds(a, b, c):
    # Convex over nonnegative arguments. The only interior candidate is
    # sqrt((1-c)/3) where p=-2(1-c)sqrt((1-c)/3)/3.
    p, q = poly(a, c), poly(b, c)
    r = (1 - c) / 3
    lo = min(p, q)
    if a * a <= r <= b * b:
        lo = min(lo, -2 * r * root(r)[1])
    return lo, max(p, q)


def interval(a, b, L, c):
    # Bound (x+1-y)(c - value) for all splits in [a,b].
    d = F(2, 3)
    x0, x1 = root(s2(a, L))[0], root(s2(b, L))[1]
    y0, y1 = root(s2(a + d, L))[0], root(s2(b + d, L))[1]
    lowx, highx = poly_bounds(x0, x1, c)
    lowy, highy = poly_bounds(y0, y1, c)
    return lowx + c - highy, highx + c - lowy


def certificate(L, maximize, a, c):
    # The rational claim c is an outer bound. The witness a must be
    # within 2e-6 of this number on the feasible side.
    delta = F(2, 10**6)
    if maximize:
        assert interval(a, a, L, c - delta)[1] < 0
    else:
        assert interval(a, a, L, c + delta)[0] > 0
    cells = [(F(0), F(1, 3), 0)]
    leaves = 0
    while cells:
        u, v, k = cells.pop()
        low, high = interval(u, v, L, c)
        if low > 0 if maximize else high < 0:
            leaves += 1
            continue
        assert k < 54, (u, v, L, c, low, high)
        half = (u + v) / 2
        cells.extend([(u, half, k + 1), (half, v, k + 1)])
    return leaves


def relaxed(L):
    if L == 1:
        return F(-10, 9), F(8, 9), 0
    maximize = L > 1
    a = seed(L, maximize)
    approx = tails(float(a), float(L))
    c = F(round(approx * 10**6) + (1 if maximize else -1), 10**6)
    leaves = certificate(L, maximize, a, c)
    if maximize:
        y2 = s2(F(2, 3), L)
        return -root(y2)[1] - y2, c, leaves
    return c, 1 - s2(F(1, 3), L), leaves


def gauss(n):
    # Gauss-Legendre on [0,1].
    result = []
    for j in range(1, n + 1):
        z = cos(pi * (j - 0.25) / (n + 0.5))
        for _ in range(10):
            p, q = 1.0, 0.0
            for k in range(1, n + 1):
                p, q = ((2 * k - 1) * z * p - (k - 1) * q) / k, p
            dp = n * (q - z * p) / (1 - z * z)
            z -= p / dp
        result.append(((z + 1) / 2, 1 / ((1 - z * z) * dp * dp)))
    assert abs(fsum(w for _, w in result) - 1) < 1e-12
    return result


def box(a, weights, n, angular):
    # In the positive octant choose the largest normalized coordinate.
    # In angular coordinates normalize actual directions. For the independent
    # volume integral normalize displacement by the side lengths instead.
    rule = gauss(n)
    entries = []
    determinant = a[0] * a[1] * a[2]
    for k in range(3):
        for u, wu in rule:
            for v, wv in rule:
                q = (1.0, u, v)
                q = q[k:] + q[:k]
                ss = sum(x * x for x in q)
                if angular:
                    y = [x / b for x, b in zip(q, a)]
                    end = 1 / max(y)
                    j = end**2 * (
                        0.5
                        - end * sum(y) / 3
                        + end**2 * (y[0] * y[1] + y[0] * y[2] + y[1] * y[2]) / 4
                        - end**3 * y[0] * y[1] * y[2] / 5
                    )
                    d = 1 - 6 * sum(x * x for x in y) * j
                    rho = 6 / (pi * (5 / 3) ** 1.5)
                    assert -1e-13 <= d <= 1 - rho * rho + 1e-13
                    contribution = 2 / pi * wu * wv * d / ss**1.5
                    r = q
                else:
                    r = tuple(x * b for x, b in zip(q, a))
                    radial = fsum(
                        s * (1 - s) * (1 - s * u) * (1 - s * v) * w for s, w in gauss3
                    )
                    contribution = (
                        12
                        * determinant
                        / pi
                        * wu
                        * wv
                        * ss
                        * radial
                        / sum(x * x for x in r) ** 1.5
                    )
                z2 = sum(w * x * x for w, x in zip(weights, r)) / sum(x * x for x in r)
                entries.append((contribution, contribution * (1 - 3 * z2)))
    d, j = map(fsum, zip(*entries))
    if not angular:
        d, j = 1 - d, -j
    return d, j / d


gauss3 = gauss(3)
if __name__ == "__main__":
    print("Axial ratio | lower | upper | rational split cells")
    for l in [F(1, 10), F(1, 5), F(1, 2), F(1), F(2), F(5), F(10), F(100)]:
        low, high, leaves = relaxed(l)
        print(f"{float(l):g}  {float(low):.9f}  {float(high):.9f}  {leaves}")
        # Alternate numerical maximization by sorting small cells by the
        # dual integrand. No interval certification in this secondary check.
        n = 6000
        L = float(l)
        t = [(i + 0.5) / n for i in range(n)]
        h = [1 - 3 * s2(x, L) for x in t]
        J = [L / (1 + (L * L - 1) * x * x) ** 1.5 for x in t]
        for cut, mult in ((low, 1), (high, -1)):
            vals = sorted(mult * (v - float(cut)) * w for v, w in zip(h, J))
            slack = fsum(vals[: n // 3]) * 3 / n
            assert abs(slack) < 0.012, (l, slack)
    print("Box semiaxes, squared axis components, angular and pair-integral (D,c*)")
    # Angular integrand has derivative breaks. Compare against smooth
    # volume cubature and repeat at a finer angular resolution.
    for a, weights in [
        ((1, 1, 1), (1, 0, 0)),
        ((1, 1, 2), (0, 0, 1)),
        ((1, 2, 3), (0.4, 0.1, 0.5)),
        ((2, 5, 4), (0.01, 0.97, 0.02)),
    ]:
        target = box(a, weights, 36, False)
        coarse = box(a, weights, 62, True)
        fine = box(a, weights, 115, True)
        print(a, weights, fine, target)
        for xx, yy, zz in zip(target, coarse, fine):
            assert abs(xx - yy) < 0.002 and abs(xx - zz) < 0.0005
        if a == (1, 1, 1):
            assert abs(target[1]) < 1e-12
            rho = 6 / (pi * (5 / 3) ** 1.5)
            assert 1 - rho ** (2 / 3) < target[0] < 1 - rho * rho
    print("All checks passed.")
