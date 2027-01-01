"""Joint spin-sector and length iteration. Only integer/rational comparisons
enter the proof. Run variance.py and long.py to regenerate the two new inputs.
"""

from fractions import Fraction as F
from pathlib import Path
import json

from check import ROOT as OLD, SHIFT, BETA, expo, power_upper as power, fixed, up
from finite import bounds, floors

ROOT = Path(__file__).resolve().parent
THERMAL_GRID = 10**210
COLD_SHIFT = F("1.401484037")
LOWER_ENERGY = F("1.40148413")
TEMPLE = F(".22")
TARGET = F(".340")
STEPS = [(64, F("1.4")), (92, F("2.25")), (128, F("3.9")), (256, F("7.8"))]


def emit(label, *values):
    print(label, *(f"{float(v):.12g}" for v in values), flush=True)


def upper(x):
    return up(x, THERMAL_GRID)


def base(M):
    """Temple bounds and a 512-site variational witness."""
    records = json.loads((ROOT / "means.json").read_text())
    trial = {}
    for n, t in [(56, 0), (56, 1), (64, 0)]:
        a, b = records[f"{n},{t}"]
        el, eu, vu = F(a, 10**12), F(a + 1, 10**12), F(b + 1, 10**12)
        y = -BETA * (eu + SHIFT * n)
        assert 0 <= y < 1
        g = expo(y)[0]
        R = M[n] - g
        assert 0 < R < 1 and R * expo(BETA * TEMPLE)[1] < g, "Temple separation"
        L = el - vu / TEMPLE
        trial[n, t] = L, eu, R
        emit(f"Temple {n} twist={t}", L, eu, R)

    # The two energy-density bounds used between 64 and 512.
    assert trial[64, 0][0] >= -LOWER_ENERGY * 64, "64 density"
    assert F(records["512,0"][0] + 1, 10**12) < -COLD_SHIFT * 512, "512 density"
    return trial


def spatial(trial, n, t):
    """Untwisted spatial remainder at n and inverse temperature 2t beta."""

    def cap(k):
        L, _, R = trial[56, k]
        w = 2 * t * BETA
        x = -w * (L + COLD_SHIFT * 56)
        D = expo(x)[1] if x >= 0 else up(1 / expo(-x)[0])
        # The shift increased, so dropping its exponential factor is safe.
        return up(D + power(up(R), (2 * t).numerator, (2 * t).denominator))

    D, Dp = cap(0), cap(1)
    v = F("0.99999999999")
    assert 1 < D < 2 * v
    assert power(v, 512, 56) + power(D - v, 512, 56) < 1, "dominant power"
    w = (D + 3 * Dp) / 4 - v
    assert 0 <= w <= D - v

    def bound(x):
        return power(up(x / v), n, 56) + 3 * power(up((D - v - x) / (3 * v)), n, 56)

    e = up(max(bound(0), bound(w)))
    emit(f"Spatial {n}", D, Dp, w, e)
    return e


def rise(x, a):
    return power(up(x), a.numerator, a.denominator)


def reserve(inputs, n, t, h, R, S):
    """At incoming inverse temperature t beta, raise physical weights to h/t."""
    _, y = floors(inputs[str(n)], n, upto=22)
    denom = expo(BETA * t * n * (LOWER_ENERGY - SHIFT))[1]
    z = [
        fixed((power(a, t.numerator, t.denominator) - F(1, 10**28)) / denom) for a in y
    ]
    z = [a for a in z if a > 0]
    peak = max(z)
    extra = R - 3 * sum(z)
    U = min(S, extra)
    q = h / t
    assert 0 < U <= extra < R < 1 and min(z) > 0 and q > 1
    v = 3 * (
        sum(rise(a, q) for a in z if a != peak) + (z.count(peak) - 1) * rise(peak, q)
    )

    def cost(x):
        return v + rise(x, q) + 3 * rise(peak + (extra - x) / 3, q)

    r, s = up(max(cost(0), cost(U))), up(rise(U, q))
    emit(f"Reserve {n}", R, S, 3 * sum(z), U, r, s)
    return r, s


def advance(n, m, r, s, e, first=0):
    """Advance to a longer even ring. The first step uses energy bounds."""
    a = F(m, n)
    assert 1 < a <= 2 and 0 < s <= r < 1
    if first:
        v = expo(BETA * first * m * (LOWER_ENERGY - COLD_SHIFT))[1]
    else:
        w = rise(1 + e, a / 2)
        u = (w * rise(1 + r, a)) ** 2 - 1
        v = w * (1 + u**2 / 2)
    X = rise(1 + r, a)
    Y = rise(1 + (4 * s - r) / 3, a)
    return up(v * X - 1), up(v * (X + 3 * Y) / 4 - 1)


def follow(e, r):
    inv = (1 + e) ** 4 * (1 + r) ** 2
    return upper(((inv - 1) * inv / 2) ** 2)


def double(r, s, e):
    W = (1 + e) ** 2 * (1 + r) ** 4 - 1
    f = (1 + e) * (1 + W**2 / 2)
    R = f * (1 + r) ** 2 - 1
    S = f * ((1 + s) ** 2 + (r - s) ** 2 / 3) - 1
    r, s = upper(max(R**2 / 3, S**2 + (R - S) ** 2 / 3)), upper(S**2)
    return r, s, follow(e, r)


def window(b, r, s, e):
    x = max(1000 * r / 921, 1000 * s / 86, 1000 * e / 85)
    inv = expo(b * TARGET / 8)[1] ** 8
    assert x < F("0.000001") and x * inv < 1, "earlier window"
    emit("Earlier-window comparison", b, x * inv)


def final(t, r, s, e):
    b = BETA * t
    assert abs(r - F("5.36501442e-13")) < F("5e-22"), "calculated bound at 256"
    for j in range(3):
        emit(f"Joint {256 << j}", b, r, s, e)
        if j != 2:
            window(b, r, s, e)
            r, s, e = double(r, s, e)
            b *= 2
    assert abs(r - F("2.14687451e-49")) < F("5e-58"), "calculated bound at 1024"
    x = max(10 * r / 7, 20 * s, 100 * e)
    assert x < F("0.000001")
    p = expo(b * TARGET / 8)[1] ** 8
    emit("Rate comparison", x, 1 / p, x * p)
    assert x * p < 1, "uniform sector exponent"


def main():
    inputs = json.loads((OLD / "finite_data.json").read_text())
    inputs.update(json.loads((ROOT / "reserve256.json").read_text()))
    M = dict(bounds(through=64))
    trial = base(M)
    n, t = STEPS[0]
    g = expo(-BETA * (trial[64, 0][1] + SHIFT * 64))[0]
    R = up(M[n] / g - 1)
    r, s = reserve(inputs, n, F(1), t, R, R)
    e = None
    for m, h in STEPS[1:]:
        R, S = advance(n, m, r, s, e, t if n == 64 else 0)
        r, s = reserve(inputs, m, t, h, R, S)
        if m == 256:
            final(h, r, s, follow(e, r))
            break
        e = spatial(trial, m, h)
        if m == 128:
            window(h * BETA, r, s, e)
        n, t = m, h


if __name__ == "__main__":
    main()
