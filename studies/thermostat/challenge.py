# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0"]
# ///
"""Fixed-point reconstruction, including the full-order mixed difference.
No calls into the floating-point analysis. All factors are included by index.
"""

import json
from csv import reader
from decimal import Decimal, localcontext
from fractions import Fraction
from math import comb, fsum
from pathlib import Path

import numpy as np

BASE = Path(__file__).resolve().parent
S = 10**12
N = 14
M = 1 << N


def raw(label):
    d = {}
    with (BASE / f"{label}.csv").open() as f, localcontext() as ctx:
        ctx.prec = 48
        rows = reader(f)
        keys = next(rows)
        assert len(keys) == 18
        d = {int(k): [] for k in keys[1:]}
        for year, row in enumerate(rows, 1750):
            assert year == int(row[0])
            for k, a in zip(d, row[1:], strict=True):
                val = round(S * Decimal(a))
                assert abs(val) < 10 * S
                d[k].append(val)
    assert all(len(t) == 351 for t in d.values())
    return {k: np.array(v, dtype=np.int64) for k, v in d.items()}


def calculate(tag):
    D = raw(tag)
    ref = json.loads((BASE / f"{tag}.json").read_text())
    # Conditional on N2O, all 13 remaining slopes are additive. Use two
    # sets of doubling sums, around the same empty reference.
    assert (1 + 2 * 14) * 10 * S * 700 < 2**63
    y = np.zeros((M, 351), dtype=np.int64)
    for n in [0, 4]:
        idx = [n]
        y[n] = D[n] - D[0]
        for i in [0, 1] + list(range(3, N)):
            mask = 1 << i
            step = (D[mask + n] - D[n]) if i <= 1 else (D[mask] - D[0])
            new = [k + mask for k in idx]
            y[new] = y[idx] + step
            idx.extend(new)
    count = [i.bit_count() for i in range(M)]
    if tag == "ssp585":
        # A margin independent of the floating control. Index 0 is 1750.
        cold = y[0::2].max(axis=0)
        hot = y[1::2].min(axis=0)
        assert cold.max() < 1698 * S // 1000
        assert np.array_equal(hot > 2 * S, np.arange(1750, 2101) >= 2059)
        assert hot[316] > 24 * S // 10 and cold[316] < 16 * S // 10
        assert np.min(np.abs(y - 2 * S)) > 60000
        for t in [2020, 2040, 2050, 2060, 2066, 2070, 2080, 2090, 2100]:
            print(t, cold[t - 1750] / S, hot[t - 1750] / S)
    # A change of half a temperature tick in each of at most 28 signed terms.
    for h in [2.0, 1.5, 3.0, 4.0]:
        table = np.maximum(y - round(h * S), 0)
        v = [int(a) for a in table[:, 1:].sum(axis=1) + table[:, :-1].sum(axis=1)]
        # Total pivotal contributions using exact fractions by level.
        denom = 2 * S
        dif = sum(a * (-1) ** (N - c) for c, a in zip(count, v, strict=True))
        phi = []
        for j in range(N):
            sums = [0] * N
            for i in range(M):
                if (i >> j) & 1:
                    sums[count[i] - 1] += v[i] - v[i ^ (1 << j)]
            phi.append(
                sum(Fraction(z, N * comb(N - 1, k) * denom) for k, z in enumerate(sums))
            )
        assert sum(phi) == Fraction(v[-1], denom)
        gap = max(
            abs(float(a) - b) for a, b in zip(phi, ref[str(h)]["full_phi"], strict=True)
        )
        print(
            tag,
            h,
            "max share gap",
            gap,
            "order 14",
            dif / denom,
            "largest area",
            max(v) / denom,
            "nonzero",
            sum(x > 0 for x in v),
            "net",
            v[-1] / denom,
            "gross",
            fsum(abs(x) for x in phi),
        )
        assert gap < 1.1e-8
        if tag == "ssp585" and h == 2:
            assert abs(dif) / denom > 350 * 14 / S * M
        if tag == "ssp245" and h == 4:
            assert v[-1] == 0 and max(v) > 0 and sum(abs(x) for x in phi) > 0
    del y, table


def hidden_peak():
    # For any desired size m, the signed count at any other mask is reduced
    # by its Hamming distance from the desired mask. Use half-integer levels.
    for m in range(1, N + 1):
        for dist in range(N + 1):
            assert max(0, 2 * (m - dist) - (2 * m - 1)) == int(dist == 0)


if __name__ == "__main__":
    hidden_peak()
    for name in ["ssp585", "ssp245", "ssp126"]:
        calculate(name)
