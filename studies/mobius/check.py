"""Twisted bond percolation. All exact checks use only the Python library.
The C++ simulation in sample.cpp is independent of the transfer operators.
Run this file from its own directory.
"""

import csv
import math
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path


def patterns(w, j):
    """2w points, 2j unmatched defects. No arc can overhang a defect."""
    n = 2 * w
    arcs = [-1] * n
    opened = []

    def recurse(k, left):
        if n - k < len(opened) + left:
            return
        if k == n:
            yield tuple(arcs)
            return
        if not opened and left:
            yield from recurse(k + 1, left - 1)
        if opened:
            i = opened.pop()
            arcs[i] = k
            arcs[k] = i
            yield from recurse(k + 1, left)
            arcs[i] = arcs[k] = -1
            opened.append(i)
        opened.append(k)
        yield from recurse(k + 1, left)
        opened.pop()

    yield from recurse(0, 2 * j)


def reflect(a):
    return tuple(len(a) - 1 - i if i >= 0 else -1 for i in a[::-1])


def connect(a, i):
    x, y = a[i], a[i + 1]
    if x == i + 1:
        return a
    if x == y == -1:
        return None
    b = list(a)
    b[i], b[i + 1] = i + 1, i
    if x >= 0:
        b[x] = y
    if y >= 0:
        b[y] = x
    return tuple(b)


def trace(w, length, j):
    """Trace with the factors of 2 for each independent bond left out."""
    basis = list(patterns(w, j))
    assert sum(reflect(a) == a for a in basis) == math.comb(w, (w - j) // 2)
    index = {a: i for i, a in enumerate(basis)}
    order = list(range(0, 2 * w - 1, 2)) + list(range(1, 2 * w - 1, 2))
    steps = [[index.get(connect(a, i), -1) for a in basis] for i in order]
    total = 0
    for k, a in enumerate(basis):
        v = [0] * len(basis)
        v[k] = 1
        for _ in range(length):
            for step in steps:
                z = v[:]
                for wt, out in zip(v, step):
                    if out >= 0:
                        z[out] += wt
                v = z
        total += v[index[reflect(a)]]
    return total


def weights(n):
    """Polynomials a_j in increasing powers."""
    yield [1]
    x, y = [1], [-1, 1]
    for _ in range(n):
        yield y
        x, y = y, [a - b for a, b in zip([0] + y, x + [0, 0])]


def transfer(w, length):
    result = [0] * (w + 1)
    for j, poly in enumerate(weights(w)):
        t = trace(w, length, j)
        for power, c in enumerate(poly):
            result[power] += t * c
    assert all(n >= 0 for n in result) and sum(result) == 2 ** ((2 * w - 1) * length)
    return result


def direct(w, length, twist=True):
    """List every edge set. Traverse signed seam heights by a depth-first search."""
    edges = []
    for x in range(length):
        for y in range(w):
            i = w * x + y
            if x + 1 < length:
                edges.append((i, i + w, 0))
            else:
                edges.append((i, w - 1 - y if twist else y, 1))
            if y + 1 < w:
                edges.append((i, i + 1, 0))
    total = [0] * (w + 1)
    for mask in range(1 << len(edges)):
        neigh = defaultdict(list)
        for e, (a, b, d) in enumerate(edges):
            if mask >> e & 1:
                neigh[a].append((b, d))
                neigh[b].append((a, -d))
        seen = {}
        count = 0
        for v in list(neigh):
            if v in seen:
                continue
            seen[v] = 0
            todo = [v]
            g = 0
            while todo:
                u = todo.pop()
                for nxt, shift in neigh[u]:
                    k = seen[u] + shift
                    if nxt in seen:
                        g = math.gcd(g, k - seen[nxt])
                    else:
                        todo.append(nxt)
                        seen[nxt] = k
            count += g
        total[count] += 1
    return total


def probabilities(ratio):
    """Conditional predictions. All calls use 0.09 <= ratio <= 100/9."""
    q = math.exp(-math.pi / ratio)
    denom = math.prod(1 - (-q) ** n for n in range(1, 251))
    p = [0.0] * 61
    for j, poly in enumerate(weights(60)):
        tr = q ** (j * (2 * j - 1) / 3) * (1 + q ** (2 * j + 1)) / denom
        for i, coeff in enumerate(poly):
            p[i] += coeff * tr
    assert abs(sum(p) - 1) < 1e-12 and min(p) >= -1e-13
    return p


def poisson(theta, ratio):
    terms = (
        math.cos(3 * theta / 4 - math.pi * k / 2)
        * math.exp(-3 * ratio / (8 * math.pi) * (theta - 2 * math.pi * k) ** 2)
        for k in range(-32, 33)
    )
    return math.fsum(terms) / math.cos(theta / 2)


def fit(n, start, end):
    # The published aspect ratios and the ranges in Pruessner and Moloney, Table 2.
    ratios = [
        9 / 100,
        1 / 9,
        4 / 25,
        1 / 4,
        9 / 25,
        4 / 9,
        25 / 36,
        1,
        36 / 25,
        9 / 4,
        50 / 18,
        4,
        25 / 4,
        9,
        100 / 9,
    ]
    data = []
    for r in ratios:
        if start <= r <= end:
            p = probabilities(r)[n]
            data.append((1 / r, math.log(p), p / (1 - p)))
    total = sum(w for x, y, w in data)
    x0 = sum(w * x for x, y, w in data) / total
    y0 = sum(w * y for x, y, w in data) / total
    sxy = sum(w * (x - x0) * (y - y0) for x, y, w in data)
    sxx = sum(w * (x - x0) ** 2 for x, y, w in data)
    alpha = -sxy / sxx
    return math.exp(y0 + x0 * alpha), alpha


def experiment():
    with Path("sample.csv").open() as f:
        raw = list(csv.reader(f))[1:]
    for row in raw:
        w, length, trials, *counts = map(int, row[1:])
        assert sum(counts) == trials
        if row[0] == "exact":
            assert counts[: w + 1] == transfer(w, length)
            continue
        assert trials == 50000
        r = w / length
        p = probabilities(r)
        pred = p[:7] + [sum(p[7:])]
        discrepancy = 0
        for c, a in zip(counts, pred):
            se = math.sqrt(a * (1 - a) / trials)
            err = abs(c / trials - a)
            # Diagnostic for finite data. No theoretical 1/W error rate is assumed.
            assert err < 4 * se + 2 / w
            if a * trials >= 10:
                discrepancy = max(discrepancy, err / se)
        print(
            f"W={w:3}, r={r:g}  any={1 - counts[0] / trials:.5f}  limit={1 - p[0]:.7f}"
            f"  largest standardised cell discrepancy (expected >=10)={discrepancy:.2f}"
        )


def main():
    assert __debug__
    if "--sample" in sys.argv:
        with tempfile.TemporaryDirectory() as d:
            exe = str(Path(d) / "sample")
            subprocess.run(["c++", "-std=c++17", "-O3", "sample.cpp", "-o", exe], check=True)
            assert subprocess.check_output([exe], text=True) == Path("sample.csv").read_text()
            print("Monte Carlo samples reproduced")
    for d in range(51):
        coeff = Counter()
        for j, poly in enumerate(weights(d)):
            for n, x in enumerate(poly):
                coeff[n] += x * math.comb(d, (d - j) // 2)
        assert all(coeff[j] == int(j == d) for j in range(d + 1))
    for w, length in [(1, 3), (2, 3), (2, 4), (3, 2), (3, 3), (4, 2)]:
        counts = transfer(w, length)
        assert counts == direct(w, length)
        print("Every graph matched by winding count at", w, length, counts)
    assert direct(3, 3, False) != transfer(3, 3)
    for w in (4, 5):
        a = transfer(w, w)
        print("Square", w, "any", float(1 - Fraction(a[0], sum(a))))
    for i in range(1, 81):
        r = i / 8
        p = probabilities(r)
        for v in (-1, 0, 1, 1.5):
            q = poisson(math.acos(v / 2), r) / poisson(math.pi / 3, r)
            assert abs(q - sum(x * v**k for k, x in enumerate(p))) < 1e-11
    windows = [(9 / 100, 25 / 36), (25 / 36, 4), (36 / 25, 100 / 9), (9 / 4, 100 / 9), (4, 100 / 9)]
    for n, (start, end) in enumerate(windows, 1):
        c, alpha = fit(n, start, end)
        print(f"Winding {n}  fitted amplitude={c:.5f}  fitted exponent={alpha:.5f}")
    experiment()


if __name__ == "__main__":
    main()
