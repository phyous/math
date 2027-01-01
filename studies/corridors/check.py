"""Exact shell coefficients and numerical checks of the finite-difference obstruction."""

from decimal import Decimal as D
from decimal import getcontext
from itertools import product
from math import gcd, isqrt

import stress

getcontext().prec = 58
PI = D("3.14159265358979323846264338327950288419716939937510582097494")
Z7 = D("1.008349277381922826839797549849796759599863560565238706417")
K = {4: 6 / PI**2, 7: 2 * PI**3 / (315 * Z7), 8: 25 / (2 * PI**4)}


def shells(d, limit):
    # Polynomial convolution of d copies of the one-dimensional theta series.
    a = [1] + [0] * limit
    for _ in range(d):
        b = a.copy()
        for i in range(1, isqrt(limit) + 1):
            k = i * i
            for j in range(limit + 1 - k):
                b[j + k] += 2 * a[j]
        a = b
    a[0] = 0
    # Remove exact common divisors by triangular inversion.
    prim = a.copy()
    for n in range(1, limit + 1):
        for g in range(2, isqrt(limit // n) + 1):
            prim[g * g * n] -= prim[n]
    assert min(prim) == 0
    for n in range(1, limit + 1):
        if d in (4, 8):
            divs = []
            for v in range(1, isqrt(n) + 1):
                if n % v == 0:
                    divs.append(v)
                    if n // v != v:
                        divs.append(n // v)
            if d == 4:
                assert a[n] == 8 * sum(x for x in divs if x % 4)
            else:
                assert a[n] == 16 * sum((-1) ** (n + x) * x**3 for x in divs)
    return prim


def brute(d):
    rad = 3 if d <= 4 else 2
    out = [0] * (rad * rad + 1)
    for v in product(range(-rad, rad + 1), repeat=d):
        n = sum(x * x for x in v)
        if 0 < n <= rad * rad and gcd(*v) == 1:
            out[n] += 1
    return out


def moment(u, n, c):
    return sum(
        (D(c[i]) / D(i).sqrt()) * (1 - u * D(i).sqrt()) ** 2 for i in range(1, n + 1)
    )


def jitter(x, h):
    # Integral over the sum of two independent uniforms on [0,h].
    if x >= 1:
        return D(0)
    stop = min(-x.ln(), 2 * h)

    def pieces(a, b, left, right):
        def primitive(t):
            et = t.exp()
            return (
                a * t * t / 2
                + b * t
                - 2 * x * et * (a * (t - 1) + b)
                + x * x * et * et * (a * (t / 2 - D(1) / 4) + b / 2)
            )

        return primitive(right) - primitive(left)

    out = pieces(1, D(0), D(0), min(stop, h))
    if stop > h:
        out += pieces(-1, 2 * h, h, stop)
    return out / (h * h)


def numerical_checks():
    stress.coefficients(K)
    stress.boundary()
    bound = 4096
    for d in (2, 3, 4, 7, 8):
        c = shells(d, bound)
        direct = brute(d)
        assert c[: len(direct)] == direct
        if d <= 3:
            continue
        if d == 4:
            for m in (16, 64, 256, 1024, 4096):
                R = D(m).sqrt()
                error = moment(1 / R, m, c) - K[d] * R ** (d - 1)
                if m == 4096:
                    assert D("-0.5099995") < error * R.sqrt() < D("-0.5099993"), (
                        "four-dimensional shell mismatch"
                    )
                print(
                    f"d=4 R={int(R)}, shell error * sqrt(R) {float(error * R.sqrt()):+.7f}"
                )
            continue
        for m in (15, 63, 255, 1023, 4095):
            a = 1 / D(m + 1).sqrt()
            b = 1 / D(m).sqrt()
            h = (b - a) / 3
            pts = [a + i * h for i in range(4)]
            vals = [moment(u, m, c) for u in pts]
            main = [K[d] * u ** (1 - d) for u in pts]
            errors = [s - t for s, t in zip(vals, main)]
            assert abs(vals[3] - 3 * vals[2] + 3 * vals[1] - vals[0]) < D("1.e-39")
            diff = abs(main[3] - 3 * main[2] + 3 * main[1] - main[0])
            lb = K[d] * d * (d * d - 1) * h**3 * b ** (-d - 2)
            norm = 8
            scale = D(m).sqrt() ** (d - 7)
            stress.obstruction(d, m, lb / (norm * scale), K[d], norm)
            assert norm * max(map(abs, errors)) >= diff > lb
            if m == 4095:
                ref = {7: D("0.782671"), 8: D("0.223047")}
                assert abs(max(map(abs, errors)) / scale - ref[d]) < D("0.00000051"), (
                    "last shell mismatch"
                )
            print(
                f"d={d} m={m:4d}, scaled max {float(max(map(abs, errors)) / scale):.6g}, lower bound value {float(lb / (8 * scale)):.6g}"
            )
        if d == 8:
            h = D(2).ln()
            for R in (8, 16, 32, 64):
                s = sum(
                    c[i] * jitter(D(i).sqrt() / R, h) / D(i).sqrt()
                    for i in range(1, R**2)
                )
                j = (1 - D(2) ** (-7)) / (7 * h)
                err = s - K[8] * R**7 * j**2
                targets = {
                    8: "-0.644414544",
                    16: "-0.425382174",
                    32: "-0.233331771",
                    64: "-0.124626407",
                }
                assert abs(err - D(targets[R])) < D("5.1e-10"), (
                    "averaged shell mismatch"
                )
                print("d=8 R", R, "twice-averaged error", f"{float(err):+.9f}")
            x = D("0.3247")
            q = 200
            # Midpoint quadrature of the triangular density, independent of its primitive.
            quad = 0
            for i in range(2 * q):
                y = (D(i) + D(".5")) / q
                quad += min(y, 2 - y) * max(0, 1 - x * (h * y).exp()) ** 2 / q
            assert abs(quad - jitter(x, h)) < D("1.e-5")
    print(
        "primitive counts, shell factorizations, local splines and radius averaging passed"
    )


if __name__ == "__main__":
    assert __debug__
    numerical_checks()
