# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0"]
# ///
"""Secondary tests on new geographic regions, plus time-spacing sensitivities."""

import csv
import hashlib
import itertools
import json
from datetime import datetime

import numpy as np

from check import upper, DIGEST, HERE, PATH, auc, coverage, engine, features, top

SECOND = "1db8b1f93f33fea8e1a40174caa1b99f3ab36fa263f40a0a5f85e9618575afe9"


def rows():
    seen = set()
    for p, h, manifest in (
        (PATH, DIGEST, "sources.json"),
        (HERE / "regions.csv", SECOND, "region-sources.json"),
    ):
        assert hashlib.sha256(p.read_bytes()).hexdigest() == h
        with p.open() as f:
            entries = list(csv.DictReader(f))
        sources = json.loads((HERE / manifest).read_text())
        for r in entries:
            assert r["id"] not in seen
            seen.add(r["id"])
        assert len(sources) == 24
        for reg, group in itertools.groupby(entries, key=lambda r: r["region"]):
            data = list(group)
            assert len(data) == sum(
                row["received"] for row in sources if row["region"] == reg
            )
            data = [r for r in data if r["type"] == "earthquake"]
            assert all("1975" <= r["time"] < "2025-11-01" for r in data)
            original = np.array([float(r["mag"]) for r in data])
            duplicate = [
                i
                for i, (a, b) in enumerate(itertools.pairwise(data), 1)
                if a["time"] == b["time"]
            ]
            if duplicate:
                assert reg == "Alaska" and len(duplicate) == 1
                j = duplicate[0]
                assert data[j]["id"] == "ak0212o88mqd"
                assert all(
                    data[j][x] == data[j - 1][x]
                    for x in ("time", "mag", "latitude", "longitude")
                )
                print(
                    "Including the additional Alaska ID",
                    measure(engine(*features(original))[:2], original),
                )
                data.pop(j)
            assert all(a["time"] < b["time"] for a, b in itertools.pairwise(data))
            m = np.array([float(r["mag"]) for r in data])
            times = np.array(
                [datetime.fromisoformat(r["time"]).timestamp() / 86400 for r in data]
            )
            decade = np.array([int(r["time"][:4]) // 10 for r in data])
            yield p != PATH, reg, m, times, decade


def neutral(g, m):
    cycles = np.cumsum(m >= 7.5) - (m >= 7.5)
    pos = m >= 7
    change = 0.0
    count = 0
    for a in np.flatnonzero(pos):
        b = g[(~pos) & (cycles == cycles[a])]
        count += len(b)
        change += np.sum(np.sign(g[a] - b)) / 2
    n = pos.sum() * (~pos).sum()
    return auc(g, pos) - change / n, count / n


def measure(scores, m):
    result = []
    for g, k in scores:
        result.extend(
            [auc(g, m >= 7), coverage(top(m), (g >= 0.865) & (k >= 0.865))[1]]
        )
    return np.array(result)


def run(reps=1999):
    batches = []
    obs = []
    for j, (extra, r, m, times, era) in enumerate(rows()):
        idx, unit, cut = features(m)
        base = engine(idx, unit, cut)[:2]
        stat = measure(base, m)
        print(
            r,
            "N M7 M7.5",
            len(m),
            (m >= 7).sum(),
            (m >= 7.5).sum(),
            "pre/post AUC, hits",
            stat.round(6),
            "bounds",
            [coverage(top(m), (g >= 0.865) & (k >= 0.865)) for g, k in base],
        )
        g = base[0][0]
        print(r, "neutral AUC and fraction in same cycle", np.round(neutral(g, m), 6))
        prev = np.maximum.accumulate(np.where(m >= 6.5, times, -np.inf))
        gap = times - np.r_[-np.inf, prev[:-1]]
        assert np.all(gap > 0)
        for days in [1, 7, 30]:
            ok = gap > days
            print(
                r,
                "exclude",
                days,
                "days",
                ok.sum(),
                (m[ok] >= 7).sum(),
                round(auc(g[ok], m[ok] >= 7), 6),
            )
        if not extra:
            continue
        obs.append(stat)
        results = []
        row = np.arange(len(m))
        for z, (label, blocks) in enumerate(
            [
                ("global", [row]),
                ("500", np.split(row, np.arange(500, len(m), 500))),
                ("decade", np.split(row, np.flatnonzero(np.diff(era)) + 1)),
            ]
        ):
            rng = np.random.default_rng(99273 + 13 * j + z)
            trials = []
            for _ in range(reps):
                if len(blocks) == 1:
                    perm = rng.permutation(row)
                else:
                    perm = row.copy()
                    for b in blocks:
                        perm[b] = rng.permutation(b)
                trials.append(measure(engine(idx[perm], unit, cut)[:2], m[perm]))
            a = np.array(trials)
            assert a[:, 2].mean() > a[:, 0].mean() + 0.1
            print(
                r,
                label,
                a.mean(axis=0).round(5),
                upper(a, stat).round(6),
            )
            results.append(a)
        batches.append(results)
    assert len(obs) == 4

    def group_stats(a):
        return np.concatenate(
            (a.mean(axis=0), (a[..., ::2] > 0.5).sum(axis=0)), axis=-1
        )

    target = group_stats(np.stack(obs))
    print(
        "Supplemental group G and top-20 mean, G positive region count", target.round(6)
    )
    for name, trial in zip(
        ["global", "500", "decade"], np.moveaxis(np.stack(batches), 1, 0), strict=True
    ):
        stats = group_stats(trial)
        tails = upper(stats, target)
        assert (
            abs(tails[0] - {"global": 0.3665, "decade": 0.6525, "500": 0.6945}[name])
            < 1e-10
        ), "supplementary AUC tail"
        if name == "global":
            assert abs(tails[4] - 0.8710) < 1e-10, "supplementary region count"
        print(
            name,
            "mean",
            stats.mean(axis=0).round(6),
            "upper",
            tails.round(6),
        )
        print(name, "intervals", np.quantile(stats, [0.025, 0.975], axis=0).round(6))


if __name__ == "__main__":
    run()
