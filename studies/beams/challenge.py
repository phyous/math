"""Exact cap-boundary controls plus an independent shooting calculation.

The Runge-Kutta output is a convergence diagnostic for section 11.
Only check_threshold uses exact arithmetic. The interval certificate for
the 1% example is separate, in check.py.
"""

from fractions import Fraction
from math import copysign, sqrt


def check_threshold():
    branches = [0, 0]
    for i in range(1, 101):
        c = Fraction(i, 101)
        m1, m2 = 2 * c - 1, c * c / (2 - c * c)
        b = max(m1, m2)
        branches[int(m1 > m2)] += 1
        k = (c * c - b) / (1 - c) ** 2
        density = 1 - k
        ring = k * (1 - c) + c
        assert 0 < k <= 1 and 0 < ring <= 1
        assert density * (1 - c) + ring == 1

        def f(x, density=density, c=c, ring=ring):
            return (
                density * (1 - max(c, x)) * (1 + max(c, x) - 2 * x)
                + 2 * ring * max(c - x, 0)
                - (1 - x) ** 2
            )

        # Reconstruct twice g by integrating the proposed energy law,
        # without using its polynomial form.
        for j in range(21):
            for x in [c * j / 20, c + (1 - c) * j / 20]:
                val = f(x)
                assert val == (b - x * x if x <= c else -k * (1 - x) ** 2)
                assert abs(val) <= b * (1 - x * x)
        if b == m1:
            assert ring == 1
        else:
            assert f(c) == -b * (1 - c * c)
        insufficient = b * Fraction(9999, 10000)
        # Feasibility imposes all three bounds on twice the initial value.
        assert max(2 * c - 1, c * c - insufficient * (1 - c * c)) > insufficient
    print("Exact budget tests along the two branches", branches)


def shoot(eta, beta, c, steps):
    gap = 1 - beta
    lam = beta + 2 * gap / (1 + sqrt(1 + 4 * eta * gap))

    def solve(r, outer):
        span = 1 - c if outer else c
        h = span / steps

        def accel(t, y, w):
            den = t * (2 - t) if outer else 1 - t * t
            z = y / den if den else r / 2
            j = w / den if den else 0.5
            v = max(0, 2 * abs(z) - beta)
            return eta * v * v - 1, 4 * eta * copysign(v, z) * j

        y, a, w, b = (0, r, 0, 1) if outer else (r, 0, 1, 0)
        for i in range(steps):
            t = h * i
            a1, b1 = accel(t, y, w)
            a2, b2 = accel(t + h / 2, y + h * a / 2, w + h * b / 2)
            a3, b3 = accel(
                t + h / 2, y + h * (a + h * a1 / 2) / 2, w + h * (b + h * b1 / 2) / 2
            )
            a4, b4 = accel(t + h, y + h * (a + h * a2 / 2), w + h * (b + h * b2 / 2))
            y += h * a + h * h * (a1 + a2 + a3) / 6
            w += h * b + h * h * (b1 + b2 + b3) / 6
            a += h * (a1 + 2 * a2 + 2 * a3 + a4) / 6
            b += h * (b1 + 2 * b2 + 2 * b3 + b4) / 6
            if w <= 0:
                return y, a, w, b
        return y, a, w, b

    def branch(outer, threshold=0):
        low, hi = 0, (lam if outer else lam / 2)
        for _ in range(46):
            r = (low + hi) / 2
            y, _, w, b = solve(r, outer)
            if w > 0 and (outer or (b > 0 and y > threshold)):
                hi = r
            else:
                low = r
        return hi, solve(hi, outer)

    r, (edge, ep, w, _) = branch(True)
    _, (value, deriv, u, slope) = branch(False, edge)
    assert u > 0 and value >= edge - 1e-7 and edge < 1e-7 and ep <= 1e-6
    assert abs(slope * (value - edge)) < 2e-6 and abs(r * w) < 2e-6
    assert -c - 1e-6 <= deriv <= -lam * c + 1e-6
    return (1 - c - deriv, r, value - edge)


def main():
    check_threshold()
    cases = [
        (1, 0, 0.99),
        (1, 0, 0.5),
        (1, 0.2, 0.5),
        (0.5, 0.01, 0.4),
        (10, 0, 0.12),
        (50, 0, 0.15),
        (50, 0.2, 0.7),
        (8, 0.4, 0.84),
        (1, 0, 0.8),
        (1, 0, 0.95),
    ]
    stops = set()
    for eta, beta, c in cases:
        lo = shoot(eta, beta, c, 600)
        hi = shoot(eta, beta, c, 1200)
        frac, r, gap = hi
        err = max(abs(a - b) for a, b in zip(lo, hi))
        stops.add((r > 1e-6, gap > 1e-6))
        print(eta, beta, c, *(f"{z:.9f}" for z in hi), f"step difference {err:.3g}")
        assert err < 1e-5
        if (eta, beta, c) == (1, 0, 0.99):
            assert abs(frac - 0.646145085) < 1e-6
        if beta >= max(2 * c - 1, c * c / (2 - c * c)):
            assert abs(frac - 1) < 1e-6
        else:
            assert frac < 1 - 1e-6
    assert any(out for out, _ in stops) and any(not out for out, _ in stops)
    assert any(inside for _, inside in stops) and any(not inside for _, inside in stops)


if __name__ == "__main__":
    main()
