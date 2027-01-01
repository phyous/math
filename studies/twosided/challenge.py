"""Independent high-precision stress test. No import from the certificate code.

Pass paths.csv as sole argument if not in this directory. Numerical stress only,
rely on the directed rational checker for the exact inequalities.
"""

import csv
from decimal import Decimal as R, getcontext, ROUND_CEILING
from itertools import combinations_with_replacement, product
from pathlib import Path
import sys

getcontext().prec = 72
Z, O = R(0), R(1)
X = R("1.247710520929772")
u = O - R(".623133845268918")
ell = X - O
v = R(".376872699184427")
D, old = R(".185461350001"), R(".185460520001")
Y = R("1.870861709648380") - R(".000010798151308") - v + D
E, W = (u + ell) / 2, R(".363886273214607") / 2
a, b, c = X - E - W, Y - W, X - E
t = R(".8035")
ref = (t, O, t)
full = (O,) * 3
corner = R(".00291")
z0, z1, z2 = map(R, [".97085", "1.338959", ".98936"])

# Ordinary Cartesian coordinates in each plane.
slope = (z2 * z2 - z0 * z0 - z1 * z1) / (2 * z0 * z1)
height = (O - slope * slope).sqrt()
axes = [(O, Z), (slope, height), (-(z0 + z1 * slope) / z2, -z1 * height / z2)]
bx = (b * b + c * c - a * a) / (2 * b)
U, V, origin = (b, Z), (bx, (c * c - bx * bx).sqrt()), (Z, Z)


def lin(p, w, q, r):
    return tuple(p * x + q * y for x, y in zip(w, r))


def dist(w, r):
    return sum((x - y) ** 2 for x, y in zip(w, r)).sqrt()


def projected(trial, T, r):
    out = Z
    for i, j in [(0, 2), (1, 0), (2, 1)]:
        edge = lin(T[i] * r[i], axes[i], -T[j] * r[j], axes[j])
        support = lin(T[i] * trial[i], axes[i], -T[j] * trial[j], axes[j])
        out += sum(x * y for x, y in zip(edge, support)) / dist(support, origin)
    return out / 2


def mm_step(s, d, w):
    # Actual prior (A.18).
    z, y, x = sorted((s, d, w))
    assert z > 0
    return x + y + max(z * (x + y) - x * y, Z) ** 2 / (4 * x * y * z)


def one_row(row):
    kind, pivot = row[:2]
    lo, hi = [R(x) / 10**6 for x in row[2:4]]
    r0, r1, r2, k, h, *data = [R(x) / 10**15 for x in row[4:]]
    trial = (r0, r1, r2)
    ip = 2 if pivot == "C" else 0
    if kind == "single":
        q = lin(data[0], U, data[1], V)
        charge = mm_step(dist(origin, q), data[2], W)
    else:
        blocks = list(zip(*[data[j::5] for j in range(5)]))
        blocks[-1] = (*blocks[-1][:-1], W - sum(x[-1] for x in blocks[:-1]))

    def at(x, y, z, d):
        r = (x, y, z)

        def F(T):
            return projected(trial, T, r)

        if kind == "single":
            defect = [
                y + z - R(".962"),
                x + y - R(".962"),
                y + (t - F(ref)) / (1 - t) - corner,
            ]["ACU".index(pivot)]
            return (
                u
                - ell
                + charge
                + a * x
                + dist(U, q) * y
                + dist(V, q) * z
                + (E - data[2]) * (x + z)
                + k * (1 - F(full))
                + h * defect
            )
        # Individual prices from (A.40) in order of increasing contraction.
        cost = u - ell
        contracted = Z
        current = origin
        share = E
        for yj, aa, bb, Dj, Wj in reversed(blocks):
            p = lin(aa, U, bb, V)
            cost += (yj - contracted) * dist(U, current) * y + yj * Wj * y
            Hrate = 1 - yj * (y - (1 - hi) * d / (t * (1 - yj) - hi))
            assert Hrate >= 0
            cost += mm_step(dist(p, current), Dj, Wj) * Hrate
            contracted, current = yj, p
            share -= Dj
        assert share >= 0
        cost += (
            a * x
            + (1 - contracted) * dist(U, current) * y
            + dist(V, current) * z
            + share * (x + z)
        )
        cost += k * (t + (O - t) * (y - d) - F(ref))
        if kind == "static":
            f = list(ref)
            f[ip] /= 1 - lo * (1 - t) / (t + (1 - t) * corner / R(".038"))
            cost += h * (t + (1 - t) * y - F(f))
        elif kind in ("near", "far"):
            f = list(full)
            factor, mu = (R("1.465"), R(".8")) if kind == "near" else (R("1.84"), Z)
            f[2 - ip] /= factor
            cost += h * (1 - (1 - O / factor) * (1 - y + d - d / lo + mu * d) - F(f))
        else:
            assert kind == "base" and h == 0
        return cost

    return max(
        at(x, y, z, d) for x, y, z in product((Z, O), repeat=3) for d in (Z, corner)
    )


def flags():
    # Displacements in F_3^J represented by first nonzero coordinate.
    count = 0
    moved = 0
    for J in (2, 3, 4, 5):
        for s in range(1, 9):
            cap = int(s * J * D / v)
            for loc in combinations_with_replacement(range(J + 1), s):
                # Literal convolution of flag differences. J means zero displacement.
                poly = [1] + [0] * (s * J)
                for pos in loc:
                    if pos < J:
                        for j in range(s * J, pos, -1):
                            poly[j] -= poly[j - pos - 1]
                value = sum(poly[: cap + 1])
                if min(loc) == J:
                    assert value == 1
                if min(loc) < J and sum(x for x in loc if x < J) < cap - s:
                    assert value == 0, "foreign-live cancellation"
                if value < 0:
                    moved += 1
                if sum(loc) <= cap:
                    # Reinterpret as signed levels. Deal remaining levels in descending order.
                    for packing in range(1, s + 1):
                        m = s // packing
                        groups = [
                            list(reversed(loc[: m * packing]))[i::m] for i in range(m)
                        ]
                        for levels in groups:
                            rate = R(sum(levels)) * v / (packing * J)
                            assert rate <= D + v / packing, "flag deal overhead"
                            count += 1
    assert moved > 100
    return count, moved


def main():
    path = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).with_name("paths.csv")
    )
    result = {}
    with path.open() as handle:
        for row in csv.reader(handle):
            result.setdefault(row[0], []).append(one_row(row))
    maxima = [max(result[k]) for k in sorted(result)]
    assert sum(map(len, result.values())) == 46
    watch = [1814538612968, 1814538637807, 1814538642785, 1814534081870, 1814535431506]
    for k, q, expected in zip(sorted(result), maxima, watch, strict=True):
        print(k, len(result[k]), str(q)[:30])
        assert (
            int((q * 10**12).to_integral_value(rounding=ROUND_CEILING)) == expected
        ), "A.18 cap"
    signed = max(max(maxima), X + u - ell, Y + u - ell)
    assert signed < 2 - D, "private width after grouping"
    eta = R(5) * R(10) ** -14
    assert (1 + eta) * (2 - D + eta) + 2 * eta < R("1.81453865"), "execution allowance"
    print("margin after output regrouping", format(2 - D - signed, ".23E"))
    print("flag group checks and negative coefficients", *flags())


if __name__ == "__main__":
    main()
