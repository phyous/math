"""Exact exclusion of all phase labels through 47, plus an independent linear test.

Run with Python 3.12 or later. No libraries are needed. Bounds are rational.
Only the human-readable labels after the checks use floating point.
"""

from collections import Counter
from fractions import Fraction as Q
from math import ceil, floor, isqrt, sqrt

D = Q(1, 100)  # maximum phase discrepancy, cycles

# Each row is merely a proposed upper bound. The search must re-find it
# and exclude every other possible set of integer winding numbers.
SEEDS = {
    4: (6, 25, 61, 129),
    5: (27, 111, 263, 512, 969),
    6: (139, 568, 1329, 2520, 4400, 8564),
}


def witness(labels, eps=D):
    """Intersect the lower strip i with the upper strip B at least possible X."""
    b = len(labels)
    u = labels[-1] + eps
    cuts = []
    for i, j in enumerate(labels[:-1], 1):
        v = j - eps
        # (v X - v²)/i² <= (u X - u²)/b², exact on the candidate branch.
        coefficient = u * i**2 - v * b**2
        assert coefficient > 0
        cuts.append(((u**2 * i**2 - v**2 * b**2) / coefficient, i))
    x, active = max(cuts)
    y = u * (x - u) / b**2
    g = x**2 / (4 * y)
    assert g > b**2
    for n, j in enumerate(labels, 1):
        low, high = j - eps, j + eps
        assert 0 < low < high < x / 2
        assert low * (x - low) <= n**2 * y <= high * (x - high)
    return x, y, g, active


def rate(n, g):
    """Outward rational bounds for 2n²/(1+sqrt(1-n²/G))."""
    z = 1 - n**2 / g
    assert z >= 0
    scale = 10**18
    low = isqrt(z.numerator * scale**2 // z.denominator)
    return Q(2 * n**2 * scale, scale + low + 1), Q(2 * n**2 * scale, scale + low)


def cut(box, n, i, ratio, lower):
    """Clip a G interval by g_n/g_i >= ratio, or <= for lower=False."""
    lo, hi = box
    s, t = ratio.numerator, ratio.denominator
    a = i**2 * s - n**2 * t
    if a <= 0:  # below or at the unattained limit at infinity
        return box if lower else None
    if i**2 * s**2 - 2 * n**2 * s * t + n**2 * t**2 > 0:
        # Above the ratio at G=n²
        return None if lower else box
    point = Q((i**2 * s**2 - n**2 * t**2) ** 2, 4 * s * (s - t) * a * t)
    if lower:
        hi = min(hi, point)
    else:
        lo = max(lo, point)
    return (lo, hi) if lo <= hi else None


def candidates(b, xmax, eps=D):
    """First method. Project onto G. Pruning ignores a final X cutoff, safely."""
    stats = Counter()

    def extend(box, labels):
        n = len(labels) + 1
        if n > b:
            yield labels, box
            return
        lo, hi = box
        a = rate(n, hi)[0] / rate(1, hi)[1]
        c = rate(n, lo)[1] / rate(1, lo)[0]
        m = labels[0]
        possible = range(ceil(a * (m - eps) - eps), floor(c * (m + eps) + eps) + 1)
        stats[n] += len(possible)
        for j in possible:
            branch = box
            for i, k in enumerate(labels, 1):
                branch = cut(branch, n, i, (j - eps) / (k + eps), True)
                if not branch:
                    break
                branch = cut(branch, n, i, (j + eps) / (k - eps), False)
                if not branch:
                    break
            else:
                yield from extend(branch, labels + (j,))

    limit = floor(eps + Q(51, 50) * xmax / (4 * b**2))
    out = []
    for m in range(1, limit + 1):
        # g_1(G) < 1.02 since G >= b² >= 16.
        top = Q(51, 50) * xmax / (4 * (m - eps))
        out.extend(extend((Q(b**2), top), (m,)))
    return out, limit, sum(stats.values())


# Independent necessary test in X = twice the distance in wavelengths.
# It does not use g_n or the ratio inversion. A strip keeps an extra
# nonnegative slack at grazing incidence. False admissions are possible,
# so this test must return a singleton containing the exact witness.
def linear(b, xmax, eps=D):
    def envelope(box, n, j):
        a = j - eps
        c = j + eps
        slack = 4 * eps**2 if 2 * c > box[0] else 0
        return (a / n**2, -(a**2) / n**2), (c / n**2, (slack - c**2) / n**2)

    def intersect(box, lower, upper):
        difference = lower[0] - upper[0]
        rhs = upper[1] - lower[1]
        if not difference:
            return box if rhs >= 0 else None
        lo, hi = box
        if difference > 0:
            hi = min(hi, rhs / difference)
        else:
            lo = max(lo, rhs / difference)
        return (lo, hi) if lo <= hi else None

    def phase(n, x, p, upper):
        # If q1=p, q_n is the smaller root q(x-q)=n² p(x-p).
        # It increases with p and decreases with x. Extend the
        # upper estimate by 2 n² p if the corner is past grazing.
        r = x**2 - 4 * n**2 * p * (x - p)
        if r < 0:
            return 2 * n**2 * p if upper else None
        scale = 10**12
        s = isqrt(r.numerator * scale**2 // r.denominator)
        return (x - Q(s + int(not upper), scale)) / 2

    def visit(box, labels, bands):
        n = len(labels) + 1
        if n > b:
            yield labels, box
            return
        start = phase(n, box[1], labels[0] - eps, False)
        if start is None:
            return
        end = phase(n, box[0], labels[0] + eps, True)
        for j in range(ceil(start - eps), floor(end + eps) + 1):
            low, high = envelope(box, n, j)
            new = box
            for a, c in bands:
                new = intersect(new, low, c)
                if not new:
                    break
                new = intersect(new, a, high)
                if not new:
                    break
            else:
                yield from visit(new, labels + (j,), bands + ((low, high),))

    out = []
    scale = 4 * b**2 - 2
    for m in range(1, floor(xmax / scale + eps) + 1):
        box = (scale * (m - eps), xmax)
        out.extend(visit(box, (m,), (envelope(box, 1, m),)))
    return out


def run():
    assert __debug__, "Run without -O so that all checks execute."
    # Strict bounds used in the analytic large-bandwidth exclusion.
    u = Q(3, 16)
    derivative = Q(90 * 9, 2 * 48**2) * (1 + 12 * u**2 + 8 * u**4)
    assert derivative**2 < (1 - 64 * D) ** 2 * (1 - u**2) ** 11
    assert Q(9, 2) * (64 * D / 90) ** 2 * Q(64, 3) ** 4 / 3**8 < Q(1, 5) ** 3
    assert (6 * Q(97, 100) / (16 * D)) * Q(4, 3) ** 4 * 3**2 > 2 * Q(64, 3) ** 2

    total = 0
    for b in range(4, 48):
        regular = tuple(n**2 for n in range(1, b + 1))
        labels = SEEDS.get(b, regular)
        x, _y, g, active = witness(labels)
        baseline = witness(regular)[0]
        rows, first, tested = candidates(b, x)
        assert len(rows) == 1 and rows[0][0] == labels and rows[0][1][0] == g, (b, rows[:3])
        assert x <= baseline and (x < baseline) == (b < 7)
        assert x < 18 * b**4
        if b <= 12:
            again = linear(b, x)
            assert again == [(labels, (x, x))], (b, again[:3])
        total += tested
        if b <= 9 or b in (12, 24, 36, 47):
            print(
                f"B={b:2}  z/lambda={float(x / 2):15.6f}  P/lambda={sqrt(g):12.6f}"
                f"  gain={float(baseline / x):.5f}  active={active},{b}"
                f"  first-label bound={first}  extensions={tested}",
                flush=True,
            )

    # Vary the wavelength at fixed physical period and propagation distance.
    G0, t0 = Q("20.562268"), Q("5.9301173")
    for a in (Q("0.999970"), Q("1.000030")):
        for n, j in enumerate(SEEDS[4], 1):
            lo, hi = rate(n, G0 / a**2)
            assert j - D < t0 * a * lo < t0 * a * hi < j + D
    assert t0 * Q("1.00004") * rate(4, G0 / Q("1.00004") ** 2)[0] > SEEDS[4][-1] + D
    # Negative control. At 0.025 cycles B=7 has an irregular design
    # shorter than the regular branch at that same relaxed tolerance.
    eps = Q(1, 40)
    g, t = Q("52.7961293"), Q("65.7106889")
    x = 4 * g * t
    assert g > 49 and x < witness(tuple(n * n for n in range(1, 8)), eps)[0]
    labels = (66, 268, 619, 1146, 1904, 3025, 5078)
    for n, j in enumerate(labels, 1):
        a, c = j - eps, j + eps
        assert c < x / 2 and a * (x - a) <= n**2 * t * x <= c * (x - c)
    print("Phase-label extensions tested", total)
    print("Independent strip test passed for 4..12")


if __name__ == "__main__":
    run()
