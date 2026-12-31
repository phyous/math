"""Replay exact pulse weights and check the contour argument two numerical ways."""

from cmath import exp, log
from fractions import Fraction as Q
from math import pi, prod, sin


def polynomial(roots):
    c = [1]
    for v, m in roots:
        for _ in range(m):
            new = [0] * (len(c) + 1)
            for j, x in enumerate(c):
                new[j] += x * v
                new[j + 1] += x
            c = new
    return c


def harmonic():
    # Exact cancellation by grouping delays modulo 5, no complex arithmetic.
    w = [sum(1 for j in range(5) if 0 <= i - j < 5) for i in range(9)]
    assert w == [1, 2, 3, 4, 5, 4, 3, 2, 1]
    for h in (0, 1):
        folded = [sum(w[i] * i**h for i in range(j, 9, 5)) for j in range(5)]
        assert len(set(folded)) == 1
    baseline = sum(Q(1, j) for j in range(1, 5))
    print("Four modes, order two.", w, "/ 25. Reduction versus convolution", 1 - Q(8, 5) / baseline)


def residues(roots, x):
    g = 0
    for v, m in roots:
        rest = [(z, n) for z, n in roots if z != v]
        inv = prod((v - z) ** (-n) for z, n in rest)
        a = exp((x - 1) * log(v)) * inv
        if m == 2:
            a *= (x - 1) / v - sum(n / (v - z) for z, n in rest)
        else:
            assert m == 1
        g += a
    assert abs(g.imag) < 2e-10
    return g.real


def integral(roots, x):
    # Independent real integral with r=exp(s), on a wide symmetric log interval.
    step = 0.02
    n = 4400
    s = 0
    for k in range(-n, n + 1):
        t = k * step
        r = exp(t).real
        value = exp(x * t).real / prod((r + v) ** m for v, m in roots).real
        assert value > 0
        s += value * (1 if abs(k) == n else 4 if k % 2 else 2)
    return s * step / 3


def test(name, F, modes, works):
    # Modes are (frequency, damping exponent, number of moment constraints).
    step = 2 * pi / F
    roots = [(exp((d + 1j * (w - F / 2)) * step), m) for w, d, m in modes]
    weights = polynomial(roots)
    assert max(abs(x.imag) for x in weights) < 1e-9
    taps = [x.real / sum(weights).real for x in weights]
    D = len(weights) - 1
    assert (min(taps) >= -1e-10) == works
    for w, d, m in modes:
        for order in range(m):
            moment = sum(
                c * (j * step) ** order * exp((d + 1j * w) * j * step) for j, c in enumerate(taps)
            )
            assert abs(moment) < 1e-9
    check = 0
    samples = 0
    for j in range(1, 4 * D):
        x = j / 4
        g = residues(roots, x)
        if j % 4 == 0:
            assert abs(g) < 1e-10
            continue
        f = (-1) ** (D + 1) * sin(pi * x) * g
        assert f > 0
        cut = sin(pi * x) ** 2 / pi * integral(roots, x)
        check = max(check, abs(f - cut))
        samples += 1
    assert check < 1e-9
    print(
        name,
        "degree",
        D,
        "minimum coefficient",
        round(min(taps), 7),
        "integral samples",
        samples,
        "max discrepancy",
        f"{check:.2g}",
    )


if __name__ == "__main__":
    harmonic()
    test("Three damped modes", 4, [(1, 0.06, 2), (2, 0.03, 1), (3, 0.06, 2)], True)
    test("Uneven", 20, [(w, 0, 1) for w in (3, 7, 10, 13, 17)], True)
    test("Boundary", 4, [(1, 0, 1), (3, 0, 1)], True)
    test("Negative coefficients", 20, [(w, 0, 1) for w in (3, 4, 16, 17)], False)
    test("Double moments", 5, [(w, 0, 2) for w in range(1, 5)], True)
    checked = 0
    for k in range(1, 10):
        for N in range(1, 7):
            for b in range(1, 16):
                r = [(exp(1j * pi * (2 * j - k) * b / (2 * N + k * b)), 1) for j in range(k + 1)]
                assert (min(w.real for w in polynomial(r)) >= -1e-8) == (b <= 2 * N)
                checked += 1
    print("Arithmetic progression sign tests", checked)
