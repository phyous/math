"""Untwisted finite lengths 4 through 131, using the main table conventions."""

from math import comb, isqrt
import json
from check import (
    BETA,
    SHIFT,
    MULTIPLICITIES,
    RADIUS,
    ROOT,
    SECTORS,
    F,
    cosine,
    errors,
    expo,
    fixed,
    linear,
    power_upper,
    thermal,
    thermal_caps,
)

RATE = F(".320")
LIMIT = F(".695")
FILTER = (5725235, -133738476, -258625222, 699640456, 1000000000)
NODES = (F("-.8033"), F("-.3912"), F(".04"), F(".4548"))


def thermal_input():
    thermal_caps()
    q = thermal.QUANTUM
    rows = json.loads((ROOT / "traces84.json").read_text())
    m = [[] for _ in range(4)]
    direct = {}
    for n in range(4, 13):
        lo, hi = expo(n * BETA * (F(3, 2) - SHIFT))
        enc = []
        for t in range(4):
            r = isqrt(int(rows[4 * (n - 4) + t]["total"]))
            e = errors(n, t)[0]
            assert r > e
            enc.append((lo * (r - e) ** 2 / q**2, hi * (r + 1 + e) ** 2 / q**2))
        direct[n] = enc[0][1]
        for a, x in zip(m, SECTORS, strict=True):
            a.append(tuple(v / 24 for v in linear(x, enc)))
    p = FILTER
    square = [
        sum(p[j] * p[k - j] for j in range(5) if 0 <= k - j < 5) for k in range(9)
    ]
    coeff = [
        sum(comb(i, j) * p[i] * LIMIT ** (i - j) for i in range(j, 5)) for j in range(5)
    ]
    assert min(coeff) > 0 and LIMIT**4 * coeff[0] ** 2 > linear(square, m[3])[1], (
        "positive V ray"
    )
    return direct, m


def bounds(through=131):
    # Hermite interpolation by remainders modulo monic polynomials.
    direct, m = thermal_input()

    def initial(nodes):
        divisor = [F(1)]
        for z in nodes:
            divisor = [
                a - z * b for a, b in zip([0] + divisor, divisor + [0], strict=True)
            ]
        assert len(divisor) == len(nodes) + 1 and divisor[-1] == 1
        return divisor[:-1], [F(1)] + [F(0)] * (len(nodes) - 1)

    def advance(d, rem):
        return [c - rem[-1] * v for c, v in zip([F(0)] + rem[:-1], d, strict=True)]

    assert all(z < LIMIT for z in NODES) and len(set(NODES)) == 4
    divisor, rem = initial(NODES * 2 + (LIMIT,))
    even, e = initial([F(".044"), F(".404")] * 2 + [RADIUS[3] ** 2])
    for n in range(4, through + 1):
        if n <= 12:
            yield n, direct[n]
        else:
            v = [
                x**n + power_upper(a[-1][1] - x**12, n, 12)
                for x, a in zip(RADIUS, m, strict=True)
            ]
            if n % 2:
                v[3] = min(v[3], linear(rem, m[3])[1])
            else:
                v[3] = min(v[3], linear(e, m[3][::2])[1])
            yield n, sum(d * u for d, u in zip(MULTIPLICITIES, v, strict=True))
        rem = advance(divisor, rem)
        if n % 2:
            e = advance(even, e)


def trial_cost(row, n, k):
    # Bound the numerator from above and the norm in both directions.
    a = b = u = 0
    for j, (g, h) in enumerate(zip(row["G"], row["H"], strict=True)):
        lo, hi = cosine((k * j) % n, n)
        w = 1 if j == 0 or 2 * j == n else 2

        def corners(x):
            return x * lo, x * hi, (x + 1) * lo, (x + 1) * hi

        a += w * min(corners(g))
        b += w * max(corners(g))
        u += w * max(corners(h))
    assert a > 0, "excitation norm"
    return F(u, a if u > 0 else b) + n * SHIFT


def floors(row, n, upto=12):
    import math

    assert len(row["G"]) == len(row["H"]) == n // 2 + 1
    assert row["bond"] < 0 and row["norm"] > 0
    x = BETA * n * (F(row["bond"] + 1, row["norm"] + 1) + SHIFT)
    x = F(math.ceil(x * 10**9), 10**9)
    g = expo(-x)[0] if x <= 0 else fixed(1 / expo(x)[1])
    marked = {}
    for k in range(n // 2, max(0, n // 2 - upto), -1):
        z = trial_cost(row, n, k)
        cost = F(math.ceil(10**6 * z), 10**6)
        assert cost > 0
        if BETA * cost > 16:
            continue
        low = fixed(1 / expo(BETA * cost)[1])
        for h in {k, n - k}:
            assert 0 < h < n and h not in marked, "momentum reused"
            marked[h] = low
    return g, list(marked.values())


def main():
    rows = json.loads((ROOT / "finite_data.json").read_text())
    ratios = []
    for n, M in bounds():
        g, y = floors(rows[str(n)], n)
        R = M - g - 3 * sum(y)
        assert 0 < g <= M < 2 * g and R >= 0
        z = max(R, max(y, default=0) + R / 3) / g
        ratios.append(z)
        print(n, len(y), float(g), float(M), float(z), flush=True)
    z = max(ratios)
    assert len(ratios) == 128
    print("largest ratio at", 4 + ratios.index(z), "=", float(z))
    assert z * expo(RATE * BETA)[1] < 1, "finite-gap implication"
    assert ratios.index(z) == 9, "maximizer length"
    assert F(".0336799941") < z < F(".0336799942"), "largest finite ratio"
    print("Strict lower bound", RATE, "for 4 <= L <= 131")


if __name__ == "__main__":
    main()
