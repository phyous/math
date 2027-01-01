"""Continuation of the spin-resolved estimate on a finite mesh."""

from fractions import Fraction as F

import json
from pathlib import Path
import sector
from check import BETA, SHIFT, expo, up

ROOT = Path(__file__).resolve().parent
STEP = 10**94
RATE = F("0.347")
MARKS = ((64, 140), (92, 230), (128, 345), (192, 540), (224, 660), (272, 840))
SCHEDULE = (
    (320, 116),
    (384, 121),
    (456, 120),
    (544, 120),
    (648, 120),
    (768, 119),
    (896, 117),
    (1040, 117),
)


def ceil94(x):
    assert x >= 0
    return F(-(-x.numerator * STEP // x.denominator), STEP)


def power94(x, p):
    """An upper bound with a checked integer-power comparison."""
    assert x >= 0 and p > 0
    a, d = p.numerator, p.denominator
    z = ceil94(x) ** a
    if d == 1:
        return ceil94(z)
    y = z.numerator * STEP**d // z.denominator
    lo, hi = 0, 1 << ((y.bit_length() + d - 1) // d)
    while hi - lo > 1:
        k = (lo + hi) // 2
        if k**d <= y:
            lo = k
        else:
            hi = k
    assert (
        (hi - 1) ** d * z.denominator <= z.numerator * STEP**d < hi**d * z.denominator
    )
    return F(hi, STEP)


def transfer(r, s, e, a):
    assert 0 <= s <= r < 1 and 0 <= e < 1 and 1 < a <= 2
    # (18) and (20). Monotonicity in r is needed for the sum only.
    w = power94(1 + e, a / 2)
    X = power94(1 + r, a)
    d = (w * X) ** 2 - 1
    v = w * (1 + d**2 / 2)
    Y = power94(1 + (4 * s - r) / 3, a)
    return ceil94(v * X - 1), ceil94(v * (X + 3 * Y) / 4 - 1)


def advance(r, s, e, a, q):
    R, S = transfer(r, s, e, a)
    assert 0 <= S <= R < 1
    # (19) without marks. Maximize over the enlarged interval [0,S].
    sn = power94(S, q)
    rn = max(3 * power94(R / 3, q), sn + 3 * power94((R - S) / 3, q))
    return rn, sn, spatial(r, s, e, a, q)


def spatial(r, s, e, a, q):
    # A separate transfer to 2n bounds the loss in spatial purity.
    R2, _ = transfer(r, s, e, F(2))
    assert R2 < 1
    I = power94(1 + e, 2 * q) * power94(1 + R2**2, q)
    en = power94((I - 1) * I / 2, a)
    return en


def sharpen(b, r, s, e):
    n = 272
    for m, k in SCHEDULE:
        q = F(k, 100)
        r, s, e = advance(r, s, e, F(m, n), q)
        n, b = m, b * q
        print("Spatial mesh", n, *(f"{float(z):.12g}" for z in (b, r, s, e)))
    assert n == 1040
    assert abs(r - F("2.920227760e-53")) < F("5e-63"), "rounded 1040-site result"
    t = max(r, 25 * s, 250 * e)
    mult = expo(RATE * b / 8)[1] ** 8
    assert t < F("0.000001") and t * mult < F(".958"), "sector mesh rate"
    print("Mesh comparison", float(t), float(t * mult))
    return t


def induction_checks():
    # Linear bounds for 0 < t <= u, after division by t.
    u = F(1, 10**6)
    a = F(1102, 1000)
    q = F(11, 10)
    D = F("2.22")
    # (1+z)^c <= 1+c z+z^2 for c in [1,2], z>=0.
    w = 1 + (a / 2) * u / 250
    X = 1 + a * u + u**2
    assert w <= 1 + F(".00221") * u and (w * X) ** 2 <= 1 + D * u
    v = w * (1 + (D * u) ** 2 / 2)
    R, S = F("1.1044"), F(".047")
    assert v <= 1 + F(".00222") * u and v * X <= 1 + R * u
    # At the simultaneous caps, the linear contributions in r cancel.
    assert v * (1 + a * u / 25 + u**2) <= 1 + S * u
    assert S < R / 4 and 3**10 * (R / 3) ** 11 < 1 and S**11 < F(".04") ** 10
    w2 = 1 + u / 250
    d2 = (w2 * (1 + u) ** 2) ** 2 - 1
    assert w2 * (1 + d2**2 / 2) * (1 + u) ** 2 <= 1 + F("2.01") * u
    i = (1 + u / 250) ** 2 * (1 + F("2.01") ** 2 * u**2) - 1
    cap = 1 + q * i + i**2
    assert cap <= 1 + F(".00881") * u and (cap - 1) * cap / 2 <= F(".0045") * u
    assert F(".0045") ** 11 < F(".004") ** 10
    # Arbitrary seam: (1-e)^(-1/2) <= 1 + e/2 + e^2.
    ew = w * (1 + u / 500 + (u / 250) ** 2)
    ed = (ew * X) ** 2 - 1
    ev = ew * (1 + ed**2 / 2)
    assert ev <= 1 + F(".0043") * u and ev * X <= 1 + F("1.11") * u
    assert ev * (1 + F(".36") * a * u + u**2) <= 1 + F(".41") * u
    return True


def marked():
    inputs = json.loads((sector.OLD / "finite_data.json").read_text())
    data = json.loads((ROOT / "marks.json").read_text())
    assert sorted(data) == ["192", "224", "272"]
    inputs.update(data)
    M = dict(sector.bounds(through=64))
    trial = sector.base(M)
    n, j = MARKS[0]
    t = F(j, 100)
    g = expo(-BETA * (trial[64, 0][1] + SHIFT * 64))[0]
    R = up(M[n] / g - 1)
    r, s = sector.reserve(inputs, n, F(1), t, R, R)
    e = None
    for m, k in MARKS[1:]:
        h = F(k, 100)
        a = F(m, n)
        if n == 64:
            R, S = sector.advance(n, m, r, s, e, t)
        else:
            R, S = transfer(r, s, e, a)
        if m <= 128:
            e = sector.spatial(trial, m, h)
        else:
            e = spatial(r, s, e, a, h / t)
        r, s = sector.reserve(inputs, m, t, h, R, S)
        n, t = m, h
        sector.emit(f"Mark {n}", t, r, s, e)
    assert n == 272
    return BETA * t, r, s, e


if __name__ == "__main__":
    assert induction_checks()
    sharpen(*marked())
