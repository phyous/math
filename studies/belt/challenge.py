"""Exact rational certificate on the exported decimal Gram matrices.

Also verifies the displayed chart from the rounded-down radial strip sums.
This checks the reduced optimization and scale, not the source astrometry.
"""

import csv
import json
from fractions import Fraction as F
from math import sqrt
from pathlib import Path

root = Path(__file__).resolve().parent
study = json.loads((root / "gravity.json").read_text(), parse_float=F)
with (root / "strips.csv").open() as f:
    arr = list(csv.DictReader(f))


def det(a, positive=False):
    # Exact condensation, without floating-point tolerances.
    if not a:
        return F(1)
    if not a[0][0]:
        assert not positive
        for i, r in enumerate(a):
            if r[0]:
                return -det([r, *a[1:i], a[0], *a[i + 1 :]])
        return F(0)
    x = a[0][0]
    if positive:
        assert x > 0
    return x * det(
        [[v - a[0][j] * r[0] / x for j, v in enumerate(r[1:], 1)] for r in a[1:]],
        positive,
    )


def check(name, item, unit):
    g = item["gram"]
    assert len(g) == 21 and g == list(map(list, zip(*g)))
    var = det(g, True) / det([r[1:] for r in g[1:]], True) / item["nu"]
    limits = []
    for key, active, ix in [
        ("bins", [1, 8, 16] if name == "timing" else [1, 16], range(1, 17)),
        ("atoms", [17, 18, 19, 20], range(17, 21)),
    ]:
        b = [[g[i][j] for j in active] for i in active]
        a = [
            det([r[:j] + [F(1)] + r[j + 1 :] for r in b]) / det(b, True)
            for j in range(len(b))
        ]

        def inner(i, a=a, active=active):
            return sum(c * g[i][j] for c, j in zip(a, active))

        assert min(a) > 0
        assert all(inner(j) == 1 for j in active)
        assert all(inner(j) > 1 for j in ix if j not in active)
        # KKT gives minimum norm. Check the four contacts against
        # accumulated strip tails including the full rounding allowance.
        col = name + "_" + key
        suffix = sum(int(r[col]) for r in arr)
        floor = suffix
        contacts = {
            int((r - F(3, 2)) * 16384): i for i, r in enumerate(study["knots"], 17)
        }
        for j, r in enumerate(arr):
            k = int(r["index"])
            if k in contacts:
                err = inner(contacts[k]) * 10**10 - suffix
                assert -200 <= err <= len(arr) - j + 200
            if name == "main" and k % 4096 == 0:
                points = (
                    [7372, 13854, 13030, 10608, 10208, 10818, 11743, 12489, 7752]
                    if key == "bins"
                    else [10000, 14377, 13177, 10558, 10125, 10393, 11141, 12352, 10000]
                )
                assert abs(suffix - points[k // 4096] * 10**6) <= 500000 + len(arr) - j
            suffix -= int(r[col])
            if j + 1 < len(arr):
                floor = min(floor, suffix + int(r[col + "_lower"]))
        assert suffix == 0
        scale = 9998 if key == "atoms" else floor // 10**6
        assert floor >= scale * 10**6
        limits.append(
            float(unit)
            * (float(inner(0)) + 1.64486 * sqrt(var * sum(a)))
            * 10000
            / scale
        )
    print(name, "bins, shells (10^21 kg)", *(round(x, 6) for x in limits))
    return [round(x * 100) for x in limits]


for name, expected in [
    ("main", [453, 297]),
    ("timing", [494, 357]),
    ("extra", [657, 470]),
    ("combined", [697, 524]),
    ("half", [453, 297]),
]:
    assert check(name, study["models"][name], study["unit_kg"] / 10**21) == expected
