"""Exact arithmetic replay, using only Python's standard library.

For full regeneration first run thermal.py and trial.py.  This file uses
their recorded inputs and verifies inequalities and ratios on both sides.
All arithmetic affecting acceptance is integer or rational.
"""

from fractions import Fraction as F
from math import comb, factorial, isqrt
from functools import lru_cache
from pathlib import Path
import json
import thermal

if not __debug__:
    raise RuntimeError("Run without -O")
ROOT = Path(__file__).resolve().parent
SHIFT = F(700741, 500000)
BETA = F(21, 2)
SECTORS = ((1, 9, 8, 6), (1, -3, 8, -6), (2, 6, -8, 0), (3, -9, 0, 6))
MULTIPLICITIES = (1, 4, 5, 3)
RADIUS = tuple(map(F, ("1.00148704", ".509", ".684", ".858231")))
# Coefficients in increasing degree for the negative and positive rays.
FILTERS = (
    (
        (-126927348, 1536829586, 1339576686, -12746622837, 10000000000),
        (93899505, 228568084, -2902300725, -1893651752, 10000000000),
    ),
    (
        (17143702, -5265555, -1275448148, 478159672, 10000000000),
        (2252804, -283776651, -616456383, 4682316269, 10000000000),
    ),
    (
        (15216313, 704363072, -1424425736, -5869590206, 10000000000),
        (62761203, -9671993, -2523657716, -444440721, 10000000000),
    ),
    (
        (170145120, -8480521, -4352252514, 522844088, 10000000000),
        (57090333, -1337265260, -2582850451, 7000202077, 10000000000),
    ),
)
ENERGY_CEILINGS = {
    38: (410584, 578750, 911597, 1307468),
    140: (
        410437,
        425140,
        466451,
        528065,
        603666,
        688560,
        779703,
        875302,
        974520,
        1077411,
        1185169,
    ),
}


GRID = 10**28


def fixed(x, d=GRID):
    return F(int(x * d), d)


def up(x, d=GRID):
    assert x >= 0
    return fixed(x, d) + F(1, d)


@lru_cache(None)
def expo(x):
    assert isinstance(x, F) and 0 <= x <= 16
    z = s = F(1)
    for j in range(1, 161):
        z *= x / j
        s += z
    # Subsequent terms shrink by a factor below 1/10.
    return fixed(s), up(s + z)


def power_upper(x, a, b):
    # x^(a/b) rounded up on a fixed grid, via integer bth root.
    assert 0 <= x <= 2 and a >= 1 and b >= 1
    p = x**a * GRID**b
    l = 0
    h = 2**a * GRID + 1
    while h - l > 1:
        m = (h + l) // 2
        if m**b <= p:
            l = m
        else:
            h = m
    assert (h - 1) ** b <= p < h**b
    return F(h, GRID)


def linear(coeffs, intervals):
    return tuple(
        sum(a * z[h ^ (a < 0)] for a, z in zip(coeffs, intervals, strict=True))
        for h in (0, 1)
    )


def errors(n, tw):
    counts = {0: 1}
    for j in range(1, n + 1):
        counts = {
            r: sum(counts.get(r + t, 0) for t in [-1, 0, 1]) for r in range(-j, j + 1)
        }
    assert sum(counts.values()) == 3**n
    coords = 2 if tw == 3 else 1
    # The triangle inequality for exact Horner iterates of a contraction.
    err = lambda d: 281 * (isqrt(coords * d) + 2) + 1
    return isqrt(sum(d * err(d) ** 2 for d in counts.values())) + 1, max(
        map(err, counts.values())
    )


def thermal_caps():
    traces = json.loads((ROOT / "traces84.json").read_text())
    assert len(traces) == 36
    q = thermal.QUANTUM
    assert thermal.MEAN == 8 * BETA and q == 2**55 and thermal.STEPS == 280
    terms = thermal.weights()
    assert all(z >= 0 for z in terms) and sum(terms) <= q
    moments = [[] for _ in SECTORS]
    for n in range(4, 13):
        lo, hi = expo(n * BETA * (F(3, 2) - SHIFT))
        enc = []
        for t in range(4):
            row = traces[4 * (n - 4) + t]
            assert (
                row["n"],
                row["twist"],
                row["Q"],
                row["J"],
                row["beta"],
                row["last_nonzero"],
            ) == (n, t, q, 280, "21/2", 171)
            assert (
                row["multiplicity_sum"] == 3**n
                and row["maximum_coordinate_row_l1"] <= 80
            )
            e, emax = errors(n, t)
            assert 160 * (q + emax) < 2**63
            assert 4 * n * (q + emax) ** 2 < 2**127 and 3**n * (q + emax) ** 2 < 2**256
            r = isqrt(int(row["total"]))
            assert r > e
            enc.append((lo * (r - e) ** 2 / q**2, hi * (r + 1 + e) ** 2 / q**2))
        for m, p in zip(moments, SECTORS, strict=True):
            m.append(tuple(z / 24 for z in linear(p, enc)))
    twelfth = []
    for a, filters, mom in zip(RADIUS, FILTERS, moments, strict=True):
        for sign, p in zip((-1, 1), filters, strict=True):
            sq = [
                sum(p[i] * p[k - i] for i in range(5) if 0 <= k - i < 5)
                for k in range(9)
            ]
            cap = linear(sq, mom)[1]
            c = [
                sum(comb(i, j) * p[i] * sign**i * a ** (i - j) for i in range(j, 5))
                for j in range(5)
            ]

            assert min(c) > 0 and a**4 * c[0] ** 2 > cap, "spatial exterior filter"
        assert a**12 < mom[-1][1] < 2 * a**12
        twelfth.append(mom[-1][1])
    caps = {}
    for n, proposal in ((38, F("1.06746")), (140, F("1.23126"))):
        value = sum(
            d * (a**n + power_upper(m - a**12, n, 12))
            for d, a, m in zip(MULTIPLICITIES, RADIUS, twelfth, strict=True)
        )
        print("Thermal upper", n, round(float(value), 12))
        assert value < proposal, "partition upper proposal"
        caps[n] = proposal
    return caps


@lru_cache(None)
def pi_bounds():
    def atan(d):
        s = sum(F((-1) ** j, (2 * j + 1) * d ** (2 * j + 1)) for j in range(32))
        return s, s + F(1, 65 * d**65)

    # Machin's identity via the tangent addition formula.
    lo, hi = linear([16, -4], [atan(5), atan(239)])
    assert 3 < lo < hi < 4 and hi - lo < F(1, 10**40)
    return lo, hi


@lru_cache(None)
def cosine(r, n):
    assert 0 <= r < n
    lo, hi = pi_bounds()
    mult = F(2 * min(r, n - r), n)
    x = fixed(mult * lo)
    # Taylor at the adjacent rational angle. Cosine is 1-Lipschitz.
    s = sum((-1) ** k * x ** (2 * k) / factorial(2 * k) for k in range(30))
    e = mult * hi - x + x**60 / factorial(60)
    assert e <= F(2, GRID)
    c = int(s * GRID)
    return c - 3, c + 3


def spin_trials():
    stored = json.loads((ROOT / "contractions.json").read_text())
    for n, claimed in ENERGY_CEILINGS.items():
        data = stored[str(n)]
        g = data["G"]
        h = data["H"]
        assert len(g) == len(h) == n // 2 + 1 and all(isinstance(v, int) for v in g + h)
        assert data["norm"] > 0 and isinstance(data["bond"], int)
        if n == 140:
            assert data["bond"] + SHIFT * data["norm"] < 0, "periodic MPS ground trial"
        assert len(claimed) - 1 < n // 2 and n % 2 == 0
        w = [1] + [2] * (n // 2 - 1) + [1]
        for k, end in enumerate(claimed):
            phase = [cosine(((n // 2 + k) * j) % n, n) for j in range(n // 2 + 1)]
            assert linear([a * b for a, b in zip(w, g, strict=True)], phase)[0] > 0, (
                "excitation norm"
            )

            def difference(u):
                c = [
                    a * (10**6 * y + (int(10**6 * SHIFT) * n - u) * x)
                    for a, x, y in zip(w, g, h, strict=True)
                ]
                return linear(c, phase)

            assert difference(end)[1] < 0, "trial energy above quoted interval"
            assert difference(end - 1)[0] > 0, "trial energy below quoted interval"
        print(n, len(claimed), "distinct trial energy intervals certified")


def seed(caps):
    for n, energies in ENERGY_CEILINGS.items():
        lower = [fixed(1 / expo(BETA * u / 10**6)[1]) for u in energies]
        y = [lower[abs(k)] for k in range(1 - len(lower), len(lower))]
        assert min(y) > 0 and max(y) < 1
        S = 3 * sum(y)
        C = 3 * sum(z**3 for z in y)
        R = caps[n] - 1 - S
        a = max(y)
        assert caps[n] < 2 and R > 0
        excess = lambda x: max(x**3, 3 * ((a + x / 3) ** 3 - a**3))
        print(n, "S,C,R", *[round(float(x), 12) for x in (S, C, R)])
        if n == 38:
            assert 3 * a <= R + 1
            D = C + excess(R + 1)
            assert D == C + (R + 1) ** 3
        else:
            W = C + excess(R)
    # The marked triplets force a physical purity bound at 140.
    q = 1 - 1 / (1 + W) ** 2
    # Convexity at length 140 forces one large spatial eigenvalue at 38.
    v = F(".999998")
    assert D / 2 < v < 1 and v < D
    assert power_upper(v, 140, 38) + power_upper(D - v, 140, 38) < 1, (
        "leading spatial power"
    )
    r = power_upper((D - v) / v, 70, 38)
    p = 1 - 1 / (1 + r) ** 2
    print("D,W,p,q", *[round(float(x), 12) for x in (D, W, p, q)])
    assert 0 < p < F(".00520") and 0 < q < F(".000133"), "initial defects"
    return F(".00520"), F(".000133")


TARGET = F(".254")
SCALE = F(25, 10**57)


def propagate(p, q):
    def f(u):
        assert 0 <= u < 1
        return u**2 / (2 * (1 - u) ** 2)

    n = 70
    b = 3 * BETA
    for _ in range(4):
        p = up(f(1 - (1 - p) ** 2 * (1 - q)), 10**90)
        q = up(f(1 - (1 - q) ** 2 * (1 - p)), 10**90)
        n *= 2
        b *= 2
    print("Tail", n, b, float(p), float(q))
    assert 2 * n == 2240 and b == 504
    t = SCALE
    assert 0 < t < F(1, 10**6)
    assert 0 < p and p**2 <= t / 10000 and 0 < q <= F(".46") * t, "tail invariant entry"
    # If p <= .01 sqrt(t), q <= .46 t, then the next two f arguments
    # are at most .021 sqrt(t), .9203 t, respectively.
    assert F(".02") + F(".46") / 1000 <= F(".021")
    assert F(".021") ** 2 / (2 * (1 - F(".021") / 1000) ** 2) < F(".0003") < F(".01")
    assert 2 * F(".46") + F(".0003") <= F(".9203")
    assert F(".9203") ** 2 / (2 * (1 - F(".9203") * t) ** 2) < F(".43") < F(".46")
    assert 2 * F(".46") + 3 * F(".0003") < F(".93") < 1 - F(".93") * t
    lo, hi = expo(b * TARGET / 16)
    assert t * hi**16 < 1, "target exponential comparison"
    print("Strict lower bound", TARGET, "for integer L >=", 2 * n)


if __name__ == "__main__":
    spin_trials()
    propagate(*seed(thermal_caps()))
