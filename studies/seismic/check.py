# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0"]
# ///
"""Dynamic Gini and Kolkata scores before vs after each catalog entry.

From the study directory, run
c++ -std=c++17 -O3 -fPIC -shared scores.cpp -o scores.so
uv run --python 3.12 check.py
No network calls. Use --short for a deterministic check without permutations.
"""

import csv
import ctypes as ct
import hashlib
import itertools
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PATH = HERE / "events.csv"
DIGEST = "fdb9b55b88acfe95795ca4cbf436f112d6c03c19164dcbb7ca980c7d595673c7"
REGIONS = ["Japan", "Indonesia", "SEAsia", "NAmerica"]
FIG8 = [7.2, 7.2, 6.6, 6.8]
THRESHOLDS = np.arange(60, 80) / 10
ENGINE = ct.CDLL(str(HERE / "scores.so")).dynamic_scores
ENGINE.restype = None
ivec = np.ctypeslib.ndpointer(dtype=np.int32, ndim=1, flags="C_CONTIGUOUS")
fvec = np.ctypeslib.ndpointer(dtype=np.float64, ndim=1, flags="C_CONTIGUOUS")
ENGINE.argtypes = [ct.c_int] * 3 + [ivec] + [fvec] * 4


def audit_extracts():
    """Check every frozen row against the geography and dates in its query."""
    from catalog import BOXES, EXTRA, STARTS, query

    for filename, manifest, boxes in (
        ("events.csv", "sources.json", BOXES),
        ("regions.csv", "region-sources.json", EXTRA),
    ):
        sources = json.loads((HERE / manifest).read_text())
        with (HERE / filename).open() as handle:
            rows = list(csv.DictReader(handle))
        assert {row["region"] for row in rows} == set(boxes)
        expected = {}
        for region, box in boxes.items():
            south, north, west, east = map(float, box)
            regional = [row for row in rows if row["region"] == region]
            for row in regional:
                assert south <= float(row["latitude"]) <= north, (
                    "latitude outside query"
                )
                assert west <= float(row["longitude"]) <= east, (
                    "longitude outside query"
                )
                assert float(row["mag"]) >= 4.5, "magnitude below query"
                assert STARTS[0] <= row["time"] < STARTS[-1]
            for start, end in itertools.pairwise(STARTS):
                count = sum(start <= row["time"] < end for row in regional)
                expected[region, query(box, start, end)] = count
        assert len(sources) == len(expected) == 24
        actual = {(s["region"], s["url"]): s["received"] for s in sources}
        assert actual == expected, "query date and count alignment"


def upper(samples, target):
    # Count equality in the upper tail. Independently locate the cut by
    # searching each sorted column, including the Monte Carlo correction.
    draws = len(samples)
    p = (1 + np.sum(samples >= target[None, :] - 1e-12, axis=0)) / (draws + 1)
    assert np.isfinite(samples).all() and np.isfinite(target).all(), (
        "undefined test statistic"
    )
    for col, ref, value in zip(samples.T, target, p, strict=True):
        below = np.searchsorted(np.sort(col), ref - 1e-12, side="left")
        assert abs(value - (1 - below / (draws + 1))) < 1e-12, "upper permutation rank"
    return p


def catalog():
    assert hashlib.sha256(PATH.read_bytes()).hexdigest() == DIGEST
    with PATH.open() as f:
        events = list(csv.DictReader(f))
    assert len(events) == 33248 and len({r["id"] for r in events}) == len(events)
    sources = json.loads((HERE / "sources.json").read_text())
    assert len(sources) == 24
    for reg in REGIONS:
        rows = [r for r in events if r["region"] == reg]
        assert sum(x["received"] for x in sources if x["region"] == reg) == len(rows)
        assert all("1975" <= r["time"] < "2025-11-01" for r in rows)
        table = [r for r in rows if r["type"] == "earthquake"]
        assert all(a["time"] < b["time"] for a, b in itertools.pairwise(table))
        yield (
            reg,
            np.array([float(r["mag"]) for r in table]),
            np.array([int(r["time"][:4]) for r in table]),
            np.array([float(r["mag"]) for r in rows]),
        )


def lag(x, first, reset):
    y = np.roll(x, 1)
    y[0] = first
    y[1:][reset[:-1]] = first
    return y


def engine(idx, unit, threshold):
    n = len(idx)
    g, k, age = np.empty((3, n))
    ENGINE(n, len(unit), int(threshold), idx, unit, g, k, age)
    g = g.round(10)
    k = k.round(10)
    cut = idx >= threshold
    return (lag(g, 0, cut), lag(k, 0.5, cut)), (g, k), age


def direct(x):
    if len(x) <= 1:
        return 0.0, 0.5
    s = np.sort(x)
    n = len(x)
    p = np.arange(1, n + 1) / n
    L = np.cumsum(s) / s.sum()
    return 2 * p @ s / s.sum() - (n + 1.0) / n, np.interp(1.0, p + L, p)


def sliding(m):
    x = 10 ** (1.5 * (m - 4.5))
    v = np.sort(np.lib.stride_tricks.sliding_window_view(x[:-1], 100), axis=1)
    L = v.cumsum(axis=1)
    L /= L[:, -1:]
    p = np.arange(1, 101) / 100
    ip = L + p - 1
    j = np.argmax(ip >= 0, axis=1)
    i = np.arange(len(j))
    f = -ip[i, j - 1] / (ip[i, j] - ip[i, j - 1])
    return np.round(1.01 - 2 * L.mean(axis=1), 10), np.round((j + f) / 100, 10)


def features(m):
    v, idx = np.unique(m, return_inverse=True)
    return idx.astype(np.int32), 10 ** (1.5 * (v - 4.5)), np.searchsorted(v, 7.5)


def rank(scores):
    """One-based midranks via runs in sorted order."""
    perm = np.argsort(scores)
    s = scores[perm]
    ix = np.flatnonzero(np.r_[True, s[1:] != s[:-1], True])
    out = np.empty(len(s))
    out[perm] = np.repeat((ix[1:] + ix[:-1] + 1) / 2, np.diff(ix))
    return out


def auc(scores, labels):
    a = labels.sum()
    if not 0 < a < len(scores):
        return np.nan
    return (rank(scores)[labels].sum() - a * (a + 1) / 2) / (a * (len(scores) - a))


def top(m):
    c = np.partition(m, -20)[-20]
    certain = m > c
    equal = m == c
    return certain, equal, 20 - int(certain.sum())


def coverage(labels, binary):
    certain, equal, left = labels
    exact = int(binary[certain].sum())
    n = int(equal.sum())
    hits = int(binary[equal].sum())
    return (
        exact + max(0, left - (n - hits)),
        exact + left * hits / n,
        exact + min(left, hits),
    )


def area_grid(scores, m):
    i = np.searchsorted(THRESHOLDS, m, side="right")
    a = (
        np.bincount(i, minlength=len(THRESHOLDS) + 1)[:0:-1]
        .cumsum()[::-1]
        .astype(float)
    )
    total = np.bincount(i, weights=rank(scores), minlength=len(THRESHOLDS) + 1)[
        :0:-1
    ].cumsum()[::-1]
    return (total - a * (a + 1) / 2) / np.where(
        a * (len(m) - a) > 0, a * (len(m) - a), np.nan
    )


def sanity():
    rng = np.random.default_rng(145)
    for _ in range(40):
        m = rng.choice([4.5, 4.6, 4.7, 4.99, 5.4, 6.3, 7.0, 7.1, 7.5, 8.4], size=220)
        before, after, age = engine(*features(m))
        v = 10 ** (1.5 * (m - 4.5))
        start = 0
        for j in range(len(m)):
            assert j - start == age[j]
            manual = direct(v[start:j])
            assert (
                abs(manual[0] - before[0][j]) + abs(manual[1] - before[1][j]) < 2.0e-9
            )
            manual = direct(v[start : j + 1])
            assert abs(manual[0] - after[0][j]) + abs(manual[1] - after[1][j]) < 2.0e-9
            if m[j] >= 7.5:
                start = j + 1
        s = sliding(m)
        for j in range(100, len(m)):
            g, k = direct(v[j - 100 : j])
            assert abs(g - s[0][j - 100]) + abs(k - s[1][j - 100]) < 2.0e-9
        for t in (before[0], after[0], before[1], age):
            pos = t[m >= 7.0, None]
            neg = t[m < 7.0]
            a = ((pos > neg) + 0.5 * (pos == neg)).mean()
            assert abs(a - auc(t, m >= 7.0)) < 1e-13
            assert abs(a - area_grid(t, m)[10]) < 1e-13
    print(
        "8,800 target rows, both alignments, 4,800 sliding windows, 160 AUC controls passed"
    )


def basic(reg, m, year, alltypes):
    anchor = FIG8[REGIONS.index(reg)]
    print(
        f"\n{reg}, earthquakes {len(m)}, all {len(alltypes)}, M7 {sum(m >= 7)}, "
        f"M{anchor} {sum(m >= anchor)}, M7.5 {sum(m >= 7.5)}"
    )
    before, after, age = engine(*features(m))
    print(
        "  positives for magnitude grid", [(x, int(np.sum(m >= x))) for x in THRESHOLDS]
    )
    assert all(np.all(x != 0.865) for x in [*before, *after])
    windows = sliding(m)
    previous = (
        lag(after[0], 0, np.zeros(len(m), bool)),
        lag(after[1], 0.5, np.zeros(len(m), bool)),
    )
    pairs = [
        ("prior", before, m),
        ("current", after, m),
        ("inclusive lag", previous, m),
        ("sliding", windows, m[100:]),
    ]
    for name, (g, k), target in pairs:
        tags = top(target)
        tests = [(g >= 0.865) & (k >= 0.865), g >= 0.865, k >= 0.865, g > k]
        print(
            name,
            "M7 G,K / anchor G,K / sweep G,K",
            *[
                round(x, 6)
                for x in (
                    auc(g, target >= 7.0),
                    auc(k, target >= 7.0),
                    auc(g, target >= anchor),
                    auc(k, target >= anchor),
                    np.nanmax(area_grid(g, target)),
                    np.nanmax(area_grid(k, target)),
                )
            ],
        )
        print(
            "  hits (min,mean,max) and overall %: both, g, k, g>k",
            [(coverage(tags, b), round(100 * float(b.mean()), 3)) for b in tests],
        )
        if name in ["prior", "current"]:
            print("  Gini sweep", np.round(area_grid(g, target), 4))
    print("  age M7 / anchor", *[round(auc(age, m >= x), 6) for x in (7.0, anchor)])
    for subset in (year < 2010, year >= 2010):
        y = m[subset] >= 7.0
        print(
            "  period n, positive, AUC prior/current/age",
            len(y),
            y.sum(),
            *[round(auc(s[subset], y), 5) for s in (before[0], after[0], age)],
        )
    dt = engine(*features(alltypes))
    print(
        "  all types M7 prior, current",
        *[round(auc(s[0], alltypes >= 7), 6) for s in dt[:2]],
    )
    return before, after, age


def controls(reg, m, year, obs, reps=4999):
    """Compare full recomputation to fixed-score pairing and time-local nulls."""
    # Columns correspond to the two score alignments with the same event order.
    idx, unit, cut = features(m)
    n = len(m)
    fig = round(10 * FIG8[REGIONS.index(reg)]) - 60

    def summary(a, b, t):
        result = []
        for g, k in (a, b):
            areas = area_grid(g, t)
            hits = (g >= 0.865) & (k >= 0.865)
            count = coverage(top(t), hits)[1]
            result.extend(
                [
                    count,
                    count - 20 * float(hits.mean()),
                    areas[10],
                    areas[fig],
                    np.nanmax(areas),
                    auc(k, t >= 7.0),
                ]
            )
        return np.array(result)

    base = summary(obs[0], obs[1], m)
    print(
        "\nResampling",
        reg,
        "before and after, columns hits / above base / M7 / anchor / max / K M7",
    )
    print("obs", np.round(base, 5))
    group = np.arange(n)
    blocks = np.split(group, np.arange(500, n, 500))
    eras = np.split(group, np.flatnonzero(np.diff(year // 10)) + 1)
    frozen = [a[m[a] < 7.5] for a in eras]
    names = ["all", "age", "500", "scores", "decade"]
    output = {}
    for pos, key in enumerate(names):
        rng = np.random.default_rng(931452 + 100 * REGIONS.index(reg) + pos)
        out = []
        draws = reps if key == "all" else 999
        for _ in range(draws):
            if key in ("all", "scores"):
                order = rng.permutation(n)
            else:
                order = group.copy()
                for mask in {"age": frozen, "500": blocks, "decade": eras}[key]:
                    order[mask] = rng.permutation(mask)
            if key == "scores":
                # Identical random permutation for both scores within each row.
                pre, post = obs[:2]
            else:
                pre, post, _ = engine(idx[order], unit, cut)
            out.append(summary(pre, post, m[order]))
        a = np.array(out)
        output[key] = a
        print(key, "replicates", len(a))
        print(key, "mean", np.round(a.mean(axis=0), 5))
        print(key, "q025", np.round(np.quantile(a, 0.025, axis=0), 5))
        print(key, "q975", np.round(np.quantile(a, 0.975, axis=0), 5))
        p = upper(a, base)
        if key == "all":
            expected = dict(
                Japan=0.3544, Indonesia=0.0054, SEAsia=0.3950, NAmerica=0.6138
            )
            assert abs(p[2] - expected[reg]) < 1e-10, "regional AUC tail"
        elif reg == "Indonesia" and key != "scores":
            assert (
                abs(p[2] - {"decade": 0.002, "age": 0.002, "500": 0.001}[key]) < 1e-10
            ), "blocked AUC tail"
        print(key, "upper", np.round(p, 5))
        assert np.all((a[:, [0, 6]] <= 20) & (a[:, [0, 6]] >= 0))
        assert np.all(np.abs(a[:, [2, 3, 4, 5, 8, 9, 10, 11]] - 0.5) <= 0.50001)
        if key == "all":
            assert a[:, 8].mean() > a[:, 2].mean() + 0.12
        print(
            key,
            "scanned against anchor",
            round((1 + sum(a[:, 4] >= base[3] - 1e-12)) / (draws + 1), 5),
            "and",
            end=" ",
        )
        print("lowest swept max", a[:, 4].min(), a[:, 10].min())
    return base, output


def synthetic():
    """Independent exponential magnitudes above 4.5 with rate log 10."""
    rng = np.random.default_rng(51706)
    n = 500000
    m = 4.5 + rng.exponential(1 / np.log(10), n)
    # Use a smaller magnitude grid for many resets since clearing the
    # tree costs a pass over all possible magnitude labels.
    m = np.floor(10 * m) / 10
    prior, same, age = engine(*features(m))
    print("\nIndependent Gutenberg-Richter simulation", len(m), "M7", sum(m >= 7.0))
    for g, k in (prior, same):
        y = m >= 7.0
        above = (g >= 0.865) & (k >= 0.865)
        print(
            "Gini AUC, joint hit frequency at M7, overall",
            round(auc(g, y), 6),
            round(above[y].mean(), 6),
            round(above.mean(), 6),
        )
    print(
        "fraction with at least seven earlier events",
        np.mean(age >= 7),
        "limit",
        0.999**7,
    )


def main():
    audit_extracts()
    sanity()
    results = {}
    for row in catalog():
        reg, m, year, _alltypes = row
        scores = basic(*row)
        if "--short" not in sys.argv:
            results[reg] = controls(reg, m, year, scores)
    synthetic()
    if not results:
        return
    base = np.array([r[0] for r in results.values()])
    assert 65.99 < base[:, 0].sum() < 66.1 and abs(base[:, 6].sum() - 78.75) < 1.0e-6
    assert (
        abs(base[:, 2].mean() - 0.529248) < 0.00001
        and abs(base[:, 8].mean() - 0.821742) < 0.00001
    )
    print("Mean across regions", np.round(base.mean(axis=0), 6))
    for name in results["Japan"][1]:
        joint = np.mean(np.stack([r[1][name] for r in results.values()]), axis=0)
        tails = upper(joint, base.mean(axis=0))
        if name in ("all", "500", "decade"):
            assert (
                abs(tails[2] - {"all": 0.0608, "500": 0.045, "decade": 0.018}[name])
                < 1e-10
            ), "pooled AUC tail"
        if name == "scores":
            assert abs(tails[6] - 0.001) < 1e-10, "fixed score tail"
        if name == "all":
            assert abs(tails[0] - 0.6128) + abs(tails[6] - 0.8440) < 1e-10, (
                "joint hit tails"
            )
            assert (
                65 < 4 * joint[:, 0].mean() < 68 and 78 < 4 * joint[:, 6].mean() <= 80
            )
            assert 0.81 < joint[:, 8].mean() < 0.85
        print(
            "regional average",
            name,
            "mean",
            np.round(joint.mean(axis=0), 6),
            "upper",
            np.round(
                tails,
                6,
            ),
        )
        print(
            "sum of 4 top-20 counts q025,50,975",
            np.round(
                4 * np.quantile(joint[:, [0, 6]], [0.025, 0.50, 0.975], axis=0), 3
            ),
        )


if __name__ == "__main__":
    main()
