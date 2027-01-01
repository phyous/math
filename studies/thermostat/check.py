# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0"]
# ///
"""Reconstruct three fixed climate experiments. No downloads or simulator needed."""

import json
from math import comb
from pathlib import Path

import numpy as np

BASE = Path(__file__).resolve().parent
ALL = np.arange(1 << 14)
BITS = (ALL[:, None] >> np.arange(14)) & 1
INTERACTIONS = BITS[:, [0, 1]] * BITS[:, [2]]
FEATURES = np.column_stack([np.ones(len(ALL), dtype=int), BITS, INTERACTIONS])
SIGNS = 2 * BITS - 1
CHI = np.column_stack(
    [np.ones(len(ALL), dtype=int), SIGNS, SIGNS[:, [0, 1]] * SIGNS[:, [2]]]
)
LEVEL = BITS.sum(axis=1)
WEIGHT = 1.0 / np.array([14 * comb(13, k) for k in range(14)])
THRESHOLDS = [2.0, 1.5, 3.0, 4.0]


def design():
    train = np.array([0] + [1 << i for i in range(14)] + [5, 6])
    strip = np.ones((12, 12), dtype=int)
    for a in range(11):
        for b in range(11):
            strip[a + 1, b + 1] = 1 if (a - b) % 11 in (1, 3, 4, 5, 9) else -1
    assert np.array_equal(strip.T @ strip, 12 * np.eye(12))
    h = np.kron(np.array([[1, 1], [1, -1]]), strip)
    selected = [1, 2, 12] + list(range(3, 12)) + [15, 16]
    balanced = ((h[:, selected] + 1) // 2) @ (1 << np.arange(14))
    # On the three gas bits, products of distinct columns contain
    # every nonconstant Walsh character. Orthogonality therefore forces
    # equal counts in the eight gas cells, even with repeated rows.
    restricted = CHI[:8, [0, 1, 2, 3, 15, 16]]
    products = {tuple(x * y) for x in restricted.T for y in restricted.T}
    assert len(products) == 8
    walsh = np.array(sorted(products))
    assert np.array_equal(walsh.T @ walsh, 8 * np.eye(8))
    candidates = [
        n for n in range(CHI.shape[1], len(balanced) + 1) if n % len(products) == 0
    ]
    assert candidates == [24], "orthogonal design size"
    assert len(set(balanced)) == 24
    assert np.array_equal(CHI[balanced].T @ CHI[balanced], 24 * np.eye(17))
    assert np.linalg.matrix_rank(FEATURES[train]) == 17
    assert np.max((CHI != CHI[0]).sum(axis=1)) == 15
    return train, balanced


def save17(folder, label, obs):
    train, _ = design()
    np.savetxt(
        folder / (label + ".csv"),
        np.column_stack([np.arange(1750, 2101), obs.T]),
        fmt=["%d"] + ["%.17g"] * 17,
        delimiter=",",
        header="year," + ",".join(map(str, train)),
        comments="",
    )


def coeff(obs):
    u = obs.copy()
    u[1:] -= obs[0]
    u[-2:] -= u[[1, 2]] + u[[3]]
    return u


def score(t, h):
    return np.trapezoid(np.maximum(t - t[:1] - h, 0.0), axis=1)


def shares(value):
    z = []
    for i in range(14):
        ids = ALL[BITS[:, i] == 0]
        z.append(WEIGHT[LEVEL[ids]] @ (value[ids + (1 << i)] - value[ids]))
    assert abs(sum(z) - value[-1] + value[0]) < 1.0e-10
    return np.array(z)


def by_layers(value):
    out = np.zeros(14)
    for k in range(1, 14):
        take = LEVEL == k
        b = BITS[take]
        t = value[take]
        out += (t @ b / comb(13, k - 1) - t @ (1 - b) / comb(13, k)) / 14
    return out + (value[-1] - value[0]) / 14


def peak(x):
    return float(np.max(np.abs(x)))


def report(label, obs, extra=None, control=None, outdir=None):
    _, balanced = design()
    co = coeff(obs)
    table = FEATURES @ co
    result = {}
    if extra is not None:
        t2 = CHI @ (CHI[balanced].T @ extra / 24)
        result["balanced_vs_17"] = peak(table - t2)
        assert result["balanced_vs_17"] < 1e-10
    if control is not None:
        print("full table gap", peak(control - table))
        result["max_kelvin"] = peak(control - table)
        assert result["max_kelvin"] < 1e-10
        if extra is not None:
            result["max_kelvin_24"] = peak(control - t2)
            assert result["max_kelvin_24"] < 1e-10
    for h in THRESHOLDS:
        value = score(table, h)
        phi = shares(value)
        assert peak(by_layers(value) - phi) < 1.0e-8
        row = {"total": float(value[-1]), "shares": phi.tolist()}
        if h == 2.0:
            row["sum_singletons"] = float(sum(value[1 << np.arange(14)]))
            row["omit_errors"] = []
            for drop in [[15], [16], [15, 16]]:
                approx = co.copy()
                approx[drop] = 0.0
                v = score(FEATURES @ approx, h)
                row["omit_errors"].append(
                    [peak(phi - shares(v)), float(v[-1] - value[-1])]
                )
            if label == "ssp585":
                assert peak(np.r_[value[-1], phi[:2]] - [141.30, 126.81, 17.45]) < 0.015
            print("2 K", value[-1], phi, "omit", row["omit_errors"])
        if control is not None:
            # Half-endpoint annual weights, independent layer formula.
            annual = np.maximum(control - control[0] - h, 0)
            ref = annual[:, 1:-1].sum(axis=1) + 0.5 * (annual[:, 0] + annual[:, -1])
            row["full_phi"] = by_layers(ref).tolist()
            row["max_phi"] = peak(phi - row["full_phi"])
            assert row["max_phi"] < 1.0e-7
            if extra is not None:
                row["max_phi_24"] = peak(shares(score(t2, h)) - row["full_phi"])
                assert row["max_phi_24"] < 1.0e-7
        result[str(h)] = row
    if outdir is not None:
        (outdir / (label + ".json")).write_text(json.dumps(result, indent=2) + "\n")
    return result


def check_probes(label, obs):
    train, _ = design()
    test = (1 << 14) - 1 - train
    assert set(test).isdisjoint(train)
    assert np.linalg.matrix_rank(FEATURES[test]) == 17
    path = BASE / (label + "-probes.csv")
    with path.open() as f:
        assert f.readline().strip() == "year," + ",".join(map(str, test))
    probe = np.loadtxt(path, delimiter=",", skiprows=1)
    assert np.array_equal(probe[:, 0], np.arange(1750, 2101))
    gap = peak(FEATURES[test] @ coeff(obs) - probe[:, 1:].T)
    print(label, "maximum archived probe error in K", gap)
    assert gap < 2e-13, "disjoint FaIR trajectories disagree"


def check_archive(label, saved):
    # Verify the archived run against the paper's upward-rounded values.
    # This is a transcription check. Fresh simulations have their own tolerance.
    upper = {
        "ssp585": [4.45, 6.22, 6.22, 28.5],
        "ssp245": [3.11, 3.56, 3.56, 8.00],
        "ssp126": [2.67, 3.11, 2.67, 14.3],
    }
    annual, balanced, difference, shares_high = upper[label]
    for key, limit in zip(
        ("max_kelvin", "max_kelvin_24", "balanced_vs_17"),
        (annual, balanced, difference),
        strict=True,
    ):
        assert limit - 0.01 < 1e15 * saved[key] <= limit, "archived annual discrepancy"
    share = max(saved[str(h)]["max_phi"] for h in THRESHOLDS)
    increment = 0.1 if shares_high >= 10 else 0.01
    assert shares_high - increment < 1e15 * share <= shares_high, (
        "archived attribution discrepancy"
    )


def main():
    for label in ("ssp585", "ssp245", "ssp126"):
        obs = np.loadtxt(BASE / (label + ".csv"), delimiter=",", skiprows=1)
        assert np.array_equal(obs[:, 0], np.arange(1750, 2101))
        assert obs.shape == (351, 18)
        check_probes(label, obs[:, 1:].T)
        calc = report(label, obs[:, 1:].T)
        saved = json.loads((BASE / (label + ".json")).read_text())
        check_archive(label, saved)
        for h in map(str, THRESHOLDS):
            assert peak(np.subtract(calc[h]["shares"], saved[h]["full_phi"])) < 1.0e-7
            assert max(saved[h]["max_phi"], saved[h]["max_phi_24"]) < 1.0e-7
        assert (
            peak(np.subtract(calc["2.0"]["omit_errors"], saved["2.0"]["omit_errors"]))
            < 1e-8
        )
    print(
        "17 runs per scenario reconstruct the archived attributions. Use simulate.py --all --balanced for fresh controls."
    )


if __name__ == "__main__":
    main()
