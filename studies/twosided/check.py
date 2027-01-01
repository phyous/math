"""Integer 3SUM. Directed rational checks of new transfer certificates.

Uses only Python's standard library. Written inputs include the pressure
inequalities and the reduction and site law lemmas of [V].
"""

import argparse
import csv
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path

target = Q("1.81453865")
signed = Q("1.8145386499")  # includes the suffix
scale = 10**15
root_scale = 10**24
t = Q(".8035")
zz = 1 - t
tiny = Q(".00291")
lo, top = 29980, 35500  # millionths
near_v = Q(".465")
far_v = Q(".84")
mu = Q(".8")
# [V] Table A.3, (A.6), (A.20).
X = Q("1.247710520929772")
Y = Q("1.679439562313645")
L = Q(".624576675660854")
H = Q(".363886273214607")
tail = Q(".129155633801310")
a, b, c = X - (L + H) / 2, Y - H / 2, X - L / 2
z = list(map(Q, [".97085", "1.338959", ".98936"]))
ref = [t, 1, t]
full = [1, 1, 1]


def upper_root(x):
    assert x > 0
    return Q(isqrt(x.numerator * root_scale**2 // x.denominator) + 1, root_scale)


def dist(q, r):
    """Coordinates are coefficients of U and V, not orthogonal components."""
    x, y = q[0] - r[0], q[1] - r[1]
    return upper_root(b * b * x * x + c * c * y * y + (b * b + c * c - a * a) * x * y)


def perimeter_gradient(r, T):
    """Componentwise lower bounds for the tangent coefficients."""
    g = [0, 0, 0]
    for i, j, k in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]:
        cos = (z[k] ** 2 - z[i] ** 2 - z[j] ** 2) / (2 * z[i] * z[j])
        assert -1 < cos < 0
        x, y = r[i] * T[i], r[j] * T[j]
        side = upper_root(x * x + y * y - 2 * cos * x * y)
        g[i] += T[i] * (x - cos * y) / (2 * side)
        g[j] += T[j] * (y - cos * x) / (2 * side)
    return g


def price(step, d, w):
    assert min(step, d, w) > 0
    return (step * d + step * w + d * w) ** 2 / (4 * step * d * w)


def calc(line):
    kind, label = line[:2]
    low, high = (Q(int(x), 10**6) for x in line[2:4])
    data = [Q(int(x), scale) for x in line[4:]]
    r, (alpha, beta), path = data[:3], data[3:5], data[5:]
    assert min(r) > 0 and min(alpha, beta) >= 0
    # Constant plus linear coefficients of r_A, r_B, r_C, d.
    gain = [a + L / 2, 0, L / 2, 0]
    const = tail

    def add(weight, T, intercept, linear_B, linear_d):
        nonlocal const
        assert weight >= 0
        const += weight * intercept
        gain[1] += weight * linear_B
        gain[3] += weight * linear_d
        for i, val in enumerate(perimeter_gradient(r, T)):
            gain[i] -= weight * val

    origin, U, V = (0, 0), (1, 0), (0, 1)
    if kind == "single":
        qi, di = path[:2], path[2]
        assert len(path) == 3 and 0 < di < L / 2
        const += price(dist(qi, origin), di, H / 2)
        gain[0] -= di
        gain[1] += dist(qi, U)
        gain[2] += dist(qi, V) - di
        add(alpha, full, 1, 0, 0)
        if label == "U":
            add(beta / zz, ref, t - zz * tiny, zz, 0)
        else:
            const -= beta * Q(".962")
            gain[1] += beta
            gain[2 if label == "A" else 0] += beta
    else:
        m = 12 if kind == "static" else 24
        assert len(path) == 5 * m
        prev_y = 1
        d_total = w_total = 0
        for k in range(m):
            y, x1, x2, di, wi = path[5 * k : 5 * k + 5]
            if k == m - 1:  # Exact residual, regardless of the last rounded entry.
                wi = H / 2 - w_total
            d_total += di
            w_total += wi
            assert 0 < y < prev_y
            assert kind == "static" or Q(".3") <= y <= Q(".45"), "transfer interval"
            assert t * (1 - y) > high
            qi = (x1, x2)
            if k == 0:
                gain[2] += dist(qi, V)
            next_q = origin if k == m - 1 else path[5 * (k + 1) + 1 : 5 * (k + 1) + 3]
            G = price(dist(qi, next_q), di, wi)
            const += G
            gain[1] += (prev_y - y) * dist(qi, U) + y * (wi - G)
            gain[3] += y * G * (1 - high) / (t * (1 - y) - high)
            prev_y = y
        assert w_total == H / 2 and 0 < d_total < L / 2
        gain[1] += prev_y * b
        gain[0] -= d_total
        gain[2] -= d_total
        add(alpha, ref, t, zz, -zz)
        T = list(ref)
        i = 0 if label == "A" else 2
        if kind == "static":
            s = low * zz / (t + zz * tiny / Q(".038"))
            T[i] /= 1 - s
            add(beta, T, t, zz, 0)
        elif kind in ("near", "far"):
            v, margin = (near_v, mu) if kind == "near" else (far_v, 0)
            T = list(full)
            T[2 - i] = 1 / (1 + v)
            k = v / (1 + v)
            add(beta, T, 1 - k, k, k * (1 / low - 1 - margin))
        else:
            assert kind == "base" and beta == 0
    return const + sum(max(0, v) for v in gain[:3]) + tiny * max(0, gain[3])


def verify_cover(rows):
    # Cover the entire response range for either choice of the maximizing input.
    expected = sorted(
        [("single", i, 0, 0) for i in "ACU"]
        + [("static", i, top, 77000) for i in "AC"]
        + [("base", "A", 0, lo)]
    )
    fixed = []
    families = {(kind, i): [] for kind in ("near", "far") for i in "AC"}
    for row in rows:
        kind, label = row[:2]
        l, h = map(int, row[2:4])
        if (kind, label) not in families:
            fixed.append((kind, label, l, h))
        else:
            assert lo <= l < h <= top
            families[kind, label].append((l, h))
    assert sorted(fixed) == expected
    for cover in families.values():
        start = lo
        for l, h in sorted(cover):
            assert l == start, "response partition"
            start = h
        assert start == top, "response endpoint"


def ceil12(q):
    return -(q.numerator * 10**12 // -q.denominator)


def constants():
    # Direct and exceptional regions.
    for i, j, k in [(0, 1, 2), (1, 2, 0)]:
        assert (z[k] ** 2 - z[i] ** 2 - z[j] ** 2) / (2 * z[i] * z[j]) <= -Q(".65")
    assert X < Q("1.248") and Y < Q("1.68")
    assert X * Q(".962") + Y * (1 - Q(".85") * Q(".962")) / Q(".65") + tail < signed
    assert X * (1 - Q(".65") * Q(".29")) / Q(".85") + Y * Q(".29") + tail < signed
    assert X * Q(".65") < Y * Q(".85")
    h0, l = (Q(k, 10**6) for k in (top, lo))
    assert tiny / Q(".038") <= Q(".077") and 1 / h0 > Q("28.1")
    assert Q(".29") / tiny - 1 > 97
    # Response and first tie.
    xlo = (1 - t * Q(".70")) / (t * Q(".70") - l)
    xhi = (1 - t * Q(".55")) / (t * Q(".55") - h0)
    assert Q(".024") < l * xlo < h0 * xhi < Q(".05"), "response range"
    cap = Q("5.2")
    cut = Q("1.75")
    gain = Q("1.018")
    assert 1 / l - 1 / h0 <= cap, "widest possible excess"
    tau = h0 * cap
    assert tau < Q(".185") and h0 - l < l
    assert (1 + Q(".024")) / (1 + Q(".024") * tau) >= gain, "initial tie factor"

    # Lower bound on Z minus the drop is concave in the excess Z/d.
    def retained(e, v):
        den = gain * (1 - e * h0) - (1 + v) * e * h0
        assert den > 0
        return e * (1 - v / den)

    assert Q(".05") < near_v < far_v
    assert retained(cut, far_v) >= 0, "long fee test"
    assert min(retained(cut, near_v), retained(cap, near_v)) >= mu, "short fee test"


def complexity():
    old_d = Q(".185460520001")
    new_d = Q(".185461350001")
    v = Q(".376872699184427")
    u = 1 - Q(".623133845268918")
    ell = X - 1
    assert L == u + ell and tail == u - ell
    assert Y == Q("1.870861709648380") - Q(".000010798151308") - v + new_d
    assert 0 < old_d < new_d < v
    signed_new = max(signed, max(X, Y) + tail)
    assert signed_new < 2 - new_d, "balance after regrouping"
    eta = Q(5, 10**14)
    total = (1 + eta) * (2 - new_d + eta) + 2 * eta
    assert total <= Q("1.814538649999240727") < target, "machine overhead"
    assert target == Q(36290773, 20000000), "quoted running time"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--paths", type=Path, default=Path(__file__).with_name("paths.csv")
    )
    path = parser.parse_args().paths
    if not __debug__:
        raise SystemExit("Run Python without -O, with assertions enabled.")
    constants()
    complexity()
    with path.open() as f:
        rows = list(csv.reader(f))
    verify_cover(rows)
    best = {}
    for row in rows:
        v = calc(row)
        best[row[0]] = max(best.get(row[0], 0), v)
    for k, v in sorted(best.items()):
        print(k, ceil12(v), "in units 10^-12, rounded up")
    assert max(best.values()) <= signed, "signed envelope"
    maxima = {
        "base": 1814538612968,
        "far": 1814538637807,
        "near": 1814538642785,
        "single": 1814534081870,
        "static": 1814535431506,
    }
    if path == Path(__file__).with_name("paths.csv"):
        assert {k: ceil12(v) for k, v in best.items()} == maxima, "published maxima"
    print("Rows", len(rows), "target", target)


if __name__ == "__main__":
    main()
