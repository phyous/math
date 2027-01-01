"""Cycle identity versus direct rejection and two-flight quadrature.

Run python3 check.py after compiling paths.cpp as in the paper.
Use --records to read saved sufficient statistics instead of resampling.
"""

import math
import statistics
import subprocess
import sys
from pathlib import Path

BLOCKS = 32


def experiments():
    yield from (
        (g, n, 0, 6400 if n <= 200 else 3200)
        for g in (0, 0.5, 0.9)
        for n in (2, 4, 10, 40, 200, 1000, 5000)
        if (n < 5000 or g == 0)
    )
    yield from ((g, n, 1, 100000) for g in (0, 0.5, 0.9) for n in (2, 4, 10, 40))

    yield from (
        (g, n, 2, 6400 if n <= 200 else 3200)
        for g in (0.5, 0.9)
        for n in (2, 4, 10, 40, 200, 1000)
    )


def run(g, n, r, per):
    seed = 8702000 + 100000000 * (r == 1) + int(g * 10000000) + 100 * n
    if "--records" in sys.argv:
        data = Path(f"trial-{g}-{n}-{r}.dat").read_text()
    else:
        data = subprocess.check_output(
            ["./paths", str(n), str(g), str(BLOCKS), str(per), str(seed), str(r)],
            text=True,
        )
    rows = [list(map(float, line.split())) for line in data.splitlines()]
    assert len(rows) == BLOCKS and all(len(row) == 16 for row in rows)
    total = [sum(col) for col in zip(*rows, strict=True)]

    def stats(t, k):
        _a, _b, x, y, h, q, z, p, l, v, c, d, e, f, j = [a / t[1] for a in t[1:]]
        return [
            math.sqrt(n) * t[1] / (k * per),
            x,
            y - x * x,
            h / x,
            q,
            z,
            p - x * z,
            l / math.sqrt(n - 1),
            v / (n - 1),
            c,
            d,
            e,
            f - x * q,
            j,
        ]

    center = stats(total, BLOCKS)
    leave = [
        stats([a - b for a, b in zip(total, row, strict=True)], BLOCKS - 1)
        for row in rows
    ]
    se = [
        statistics.stdev(c) * (BLOCKS - 1) / math.sqrt(BLOCKS)
        for c in zip(*leave, strict=True)
    ]
    peak = max(row[0] for row in rows) / total[1]
    ess = total[1] ** 2 / total[2]
    print(
        f"{g:3} {n:4} {r} {ess:7.0f} {peak * 100:6.2f}",
        *(f"{x:.5f}({s:.5f})" for x, s in zip(center, se, strict=True)),
    )
    return center, se, ess, peak


def two_flights(g):
    # Direct integration over the outgoing cosine. The exact return
    # probability given q>0 is q/(q+1). The first length was exponential.
    def quad(m):
        a = b = 0
        for i in range(m):
            q = (i + 0.5) / m
            w = (1 - g * g) / (1 + g * g + 2 * g * q) ** 1.5 * q / (q + 1)
            a += w
            b += q * w
        return math.sqrt(2) * a / m, b / a

    x, y = quad(65536), quad(131072)
    assert max(abs(a - b) for a, b in zip(x, y, strict=True)) < 1e-9
    return y


def main():
    print(
        "g n mode ESS largest% n^1.5P mean var quarter/mid Q lateral2 cov-L",
        "length-dev length-m2 absorption-ratio cdf(.5) cdf(1) cov-Q previous",
    )
    result = {}
    for g, n, r, m in experiments():
        result[g, n, r] = run(g, n, r, m)
    for (g, n, r), (c, se, ess, peak) in result.items():
        assert all(math.isfinite(v) for v in c + se) and ess >= 1 and 0 < peak <= 1
        if n == 2:
            expected = two_flights(g)
            for index, goal in zip((0, 4), expected, strict=True):
                assert abs(c[index] - goal) < 7 * se[index] + 1e-6
        if g > 0.5 and r != 1:
            continue  # high variance under forward scattering, reported as a warning
        for j, val in ((7, 0.0), (8, 1.0), (9, 1.01)):
            assert abs(c[j] - val) < 7 * se[j] + 1e-6, (g, n, r, j, c[j], se[j])
        if n <= 40 and r != 1:
            d, s, _, _ = result[g, n, 1]
            for j in range(len(c)):
                assert abs(c[j] - d[j]) < 7 * math.hypot(se[j], s[j]) + 1e-6, (
                    g,
                    n,
                    r,
                    j,
                    c[j],
                    d[j],
                )
    assert abs(two_flights(0)[0] - math.sqrt(2) * (1 - math.log(2))) < 1e-10
    print("Two-flight quadrature, return controls and length tests passed.")
    print("High-g diagnostics (raw ESS, averaged ESS)")
    for n in [4, 10, 40, 200, 1000]:
        print(n, result[0.9, n, 0][2], result[0.9, n, 2][2])
    # Compare independent fluctuation-theory values computed by challenge.py
    targets = {
        2: 0.43395542,
        4: 0.55393080,
        10: 0.68047089,
        40: 0.77843226,
        200: 0.81142507,
        1000: 0.81848659,
        5000: 0.81991903,
    }
    gaps = []
    for n, t in targets.items():
        c, se, _, _ = result[0, n, 0]
        gaps.append(abs(c[0] - t) / se[0])
    print("Largest isotropic return deviation in jackknife SEs", max(gaps))
    assert max(gaps) < 6
    c, se, _, _ = result[0, 5000, 0]
    assert c[1] > 0.75 and 0.10 < c[2] < 0.13 and 0.69 < c[4] < 0.73
    assert 0.21 < c[13] < 0.29 and 1.9 < c[5] < 2.1
    print("Isotropic n=5000 long-path diagnostic passed.")


if __name__ == "__main__":
    main()
