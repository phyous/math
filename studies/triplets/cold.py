# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""A low-temperature certificate from marked multiplets and temperature interpolation.
Acceptance uses rational arithmetic and outward real balls. Decimal display only.
"""

import json, math
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from pathlib import Path
from flint import arb as B, fmpq, ctx
import sector
from finite import bounds, cosine
from multiplet import levels

ROOT = Path(__file__).resolve().parent
T0 = F(25, 2)
SUBDIV = 128
TARGET = F(392, 1000)
LADDER = [-113854, -112597, -111969, -111655, -111498, -111419, -111379]


def ball(x):
    if isinstance(x, F):
        return B(fmpq(x.numerator, x.denominator))
    return B(x)


def exp(x):
    return ball(x).exp()


def power(x, p):
    assert x >= 0 and p > 0
    return x ** ball(p)


def result(label, x):
    assert x.is_finite()
    print(label, x.str(12), flush=True)


def mode_upper(row, n, k, top=True):
    lower = upper = energy = 0
    for i, (g, h) in enumerate(zip(row["G"], row["H"], strict=True)):
        assert type(g) is int and type(h) is int
        lo, hi = cosine(k * i % n, n)
        weight = 1 if i == 0 or 2 * i == n else 2

        def corners(x):
            return x * lo, x * hi, (x + 22) * lo, (x + 22) * hi

        lower += weight * min(corners(g))
        upper += weight * max(corners(g))
        energy += weight * (max if top else min)(corners(h))
    assert lower > 0, "one-particle norm"
    divisor = upper if (energy <= 0) == top else lower
    return F(energy, divisor) + n * sector.SHIFT


class Pressure:
    def __init__(self):
        self.trial = sector.base(dict(bounds(64)))
        self.dyadic = []
        self.rates = {}
        for k in (0, 1):
            assert self.trial[56, k][2] < F("0.08625")
        marks = {}
        for n, row in json.loads((ROOT / "sweep.json").read_text()).items():
            assert int(n) not in marks
            marks[int(n)] = row
        self.marks = marks

    @lru_cache(None)
    def direct(self, b, n):
        assert 25 <= b <= 200 and n >= 56

        def weight(k):
            e, _, v = self.trial[56, k]
            return exp(-b * (e + 56 * sector.COLD_SHIFT)) + power(
                ball(v), b / sector.BETA
            )

        d, w = weight(0), weight(1)
        y = B(".99999999999")
        assert 1 < d < 2 * y and power(y, F(512, 56)) + power(d - y, F(512, 56)) < 1
        a = (d + 3 * w) / 4 - y
        assert 0 < a < d - y

        def phi(s):
            return power(s / y, F(n, 56)) + 3 * power((d - y - s) / (3 * y), F(n, 56))

        return phi(B(0)).max(phi(a))

    @lru_cache(None)
    def spatial(self, b, n):
        if b <= 200:
            return self.direct(b, n)
        for end, m, rate in self.dyadic:
            if b <= end:
                assert n >= m, "spatial length"
                return exp(n * rate)
        raise ValueError((b, n))

    def certify(self, b, D):
        # From d_b control, build a thermal envelope throughout [2b,4b].
        k = len(self.dyadic)
        assert b == 100 * (2**k)
        m = 276 * (2**k)
        cap = exp(-F(37, 100) * b) / 10
        assert D < cap, "dyadic budget"
        P = self.spatial(2 * b, m)
        # exp(m cap)(1+P)^2-1 without cancellation.
        p = (m * cap).expm1() * (1 + P) ** 2 + P * (2 + P)
        slope = F(LADDER[k], 10**6)
        assert p < exp(m * slope) < 1, "dyadic envelope"
        self.dyadic.append((4 * b, m, slope))

    @lru_cache(None)
    def energies(self, n):
        row = self.marks[n]
        assert n >= 64 and n % 2 == 0 and len(row["G"]) == len(row["H"]) == n // 2 + 1
        out = []
        for i in range(22):
            z = mode_upper(row, n, n // 2 - i)
            upper = F(math.ceil(z * 10**6), 10**6)
            if upper * sector.BETA > 16:
                continue
            h = upper + n * (sector.LOWER_ENERGY - sector.SHIFT)
            assert h > 0
            out.extend([h] * (1 if i == 0 else 2))
        assert out and out[0] == min(out) and len(out) == len(set(out)) * 2 - 1
        return out

    def start(self, b):
        assert b > T0
        n = 112
        # Inputs: §14 table. Values from the cited thermal and trial certificates.
        m = [
            F(i, 10**9)
            for i in (
                410299402,
                432983170,
                494657440,
                582615028,
                686179679,
                798529220,
                915573739,
                1034802705,
                1154584696,
                1273787417,
                1391573687,
            )
        ]
        var = [F(i, 10**9) for i in (282356, 287229, 309182)]
        Z = (
            B("1.00060246") ** n
            + B(".738") ** n
            + 4 * B(".544") ** n
            + 5 * B(".714") ** n
            + 3 * (B(".855") ** n + B(".812") ** n)
        )
        g = exp(T0 * n * (sector.COLD_SHIFT - sector.SHIFT))
        row = self.marks[112]
        assert len(row["G"]) == len(row["H"]) == 57
        for i, ceiling in enumerate(m):
            assert (
                ceiling - F(1, 10**9)
                <= mode_upper(row, 112, 56 - i, False)
                <= mode_upper(row, 112, 56 - i)
                <= ceiling
            ), "single-mode input"
        assert Z < 2 * g, "initial uniqueness"
        ranks = [3] + [6] * 10
        ell = [exp(-T0 * x) for x in m]
        weights = list(zip(ell, ranks, strict=True))
        pack = [(exp(-T0 * F(E, 10**6)), r) for E, r in levels()]
        assert len(pack) == 44 and sum(r for z, r in pack) == 267, "pair coverage"
        assert all(r >= 2 and 0 < z < ell[3] for z, r in pack)
        weights += pack
        q = F(b, T0)
        W = Z - g - sum(c * z for z, c in weights)
        assert 0 < W < B(".00442"), "initial budget"
        result("pair floors", sum(c * z for z, c in pack))
        result("unassigned", W)
        base = sum(c * power(z, q) for z, c in weights)
        vmax = [F(i, 10**5) for i in (55, 66, 58)]
        lows = [F(i, 10**5) for i in (40788, 43106, 49105)]
        highs = [F(i, 10**4) for i in (5322, 5900, 5883)]
        lines = []
        for i in range(3):
            cap = vmax[i]
            lo, hi = lows[i], highs[i]
            c = ranks[i]
            mu = m[i]
            lower = mu - F(1, 10**9)
            assert lo < lower <= mu < hi and (lower - lo) * (hi - mu) > var[i], (
                "variance"
            )
            assert exp(-T0 * lo) < ell[i] + ball(cap / c)
            assert W - ball(cap) < c * exp(-T0 * hi), "first cap"
            line = []
            for j in range(SUBDIV + 1):
                y = ball(cap * j / SUBDIV)
                a = ell[i] + y / c
                first = c * (power(a, q) - power(ell[i], q))
                gap = ball(lower) + a.log() / ball(T0)
                extra = B(0)
                if j > 0 and gap > 0:
                    extra = exp(-ball(T0) * (ball(mu) + ball(var[i]) / gap))
                line.append((y, first, extra))
            lines.append(line)
        other = {}
        for z, c in weights[3:]:
            other[c] = other.get(c, B(0)).max(z)
        zero = B(0)
        largest = zero
        nbox = 0

        def branch(idx, size):
            nonlocal largest, nbox
            low = [lines[i][j] for i, j in enumerate(idx)]
            reserved = sum(ranks[i] * low[i][2] for i in range(3))
            if sum(x[0] for x in low) + reserved > W:
                return
            nbox += 1
            remain = W - reserved
            fee = dict(other)
            second = zero
            for i, (_, _, z) in enumerate(low):
                c = ranks[i]
                fee[c] = fee.get(c, zero).max(z)
                second += c * power(z, q)
            peak = zero
            for choice in product((0, size), repeat=3):
                ys = [lines[i][idx[i] + v] for i, v in enumerate(choice)]
                h = (remain - sum(x[0] for x in ys)).upper().max(zero)
                delta = power(h, q)
                for c, z in fee.items():
                    delta = delta.max(c * (power(z + h / c, q) - power(z, q)))
                total = second + delta + sum(x[1] for x in ys)
                peak = peak.max(total.upper())
            if size == 1:
                largest = largest.max(peak)
            elif not peak <= largest:
                assert size % 2 == 0
                half = size // 2
                for step in product((half, 0), (half, 0), (0, half)):
                    branch([j + offset for j, offset in zip(idx, step)], half)

        branch([0, 0, 0], SUBDIV)
        assert nbox > 0
        print(nbox, "non-excluded boxes")
        return (2 * (base + largest) / power(g, q) + self.spatial(2 * b, n)) / n

    def run(self, delta=TARGET):
        spec = json.loads((ROOT / "ladder.json").read_text())
        b = F(spec["base"], 1000)
        assert b == F(57, 2), "starting temperature"
        D = self.start(b)
        result("initial pressure", D)
        for t, n in spec["plan"]:
            c = F(t, 1000)
            assert type(n) is int and n % 2 == 0 and n >= 64 and b < c <= 2 * b
            x = n * D + 2 * self.spatial(b, n)
            assert 0 < x < B(".005"), "purity"
            s = x / (2 * (1 - x) ** 2)
            q = c / b
            if c <= 300:
                z = [exp(-b * v) for v in self.energies(n)]
                assert 3 * sum(z) <= s, "marks exceed total"
                cost = power(s / 3 - sum(z[1:]), q) + sum(power(w, q) for w in z[1:])
            else:
                cost = power(s / 3, q)
            D = (6 * cost + self.spatial(2 * c, n)) / n
            assert D > 0
            b = c
            self.rates[b] = D
            if b == 100 * (2 ** len(self.dyadic)):
                result("d" + str(b), D)
                if b * 1000 < spec["plan"][-1][0]:
                    self.certify(b, D)
        a = 2304
        limit = B(0)
        for lo, hi, t in spec["windows"]:
            assert lo == a and type(hi) is int and lo <= hi, "interval coverage"
            c = F(t, 1000)
            y = self.spatial(2 * c, lo)
            assert 0 < y < 1
            x = hi * self.rates[c] + 2 * self.spatial(c, lo) + y / (1 - y)
            assert 0 < x < B(".005")
            u = exp(c * delta) * x / (2 * (1 - x) ** 2)
            limit = limit.max(u)
            a = hi + 1
        result("window cost", limit)
        assert a == 45600 and b == 12800, "induction start"
        x = (a * D).max(8 * self.spatial(b, a))
        assert 0 < x < B(".0001")
        tail = 16 * x * exp(b * delta)
        result("tail cost", tail)
        assert limit < 1, "window test"
        assert tail < 1, "infinite tail"
        print(
            "verified",
            delta,
            "for every seam rotation and length at least 2304; tail from",
            a,
        )


if __name__ == "__main__":
    ctx.prec = 320
    Pressure().run()
