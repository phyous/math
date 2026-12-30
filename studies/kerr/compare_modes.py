"""Exactly sum independently recorded modes and compare after calculation."""

from fractions import Fraction as Q
from pathlib import Path
from collections import defaultdict
import json
import b9_local

base = Path(__file__).resolve().parent


def load(name, order, sector):
    data = json.loads((base / "results" / name).read_text())
    assert data["spin_max"] == 10 and data["half_order"] == order
    modes = {}
    for row in data["rows"]:
        key = row["m"], row["n"]
        assert key not in modes
        modes[key] = {
            tuple(map(int, k.split(","))): Q(v) for k, v in row["terms"].items()
        }
        for (j, e), v in modes[key].items():
            assert 0 <= j <= 10 and 2 * abs(key[1]) <= e <= 2 * order and e % 2 == 0
    if sector:
        expect = {(m, n) for m in sector for n in range(-order, order + 1)}
        assert set(modes) == expect
    return modes


def sum_modes(modes):
    agg = defaultdict(Q)
    for series in modes.values():
        for code, num in series.items():
            agg[code] += num
    return agg


def compare():
    pilot = load("pilot.json", 13, None)
    small = load("base26.json", 13, (1, 2))
    full = load("extended1.json", 16, (1,)) | load("extended2.json", 16, (2,))
    assert set(pilot) == {(m, n) for m in (1, 2) for n in (0, -1, 1, -2)}
    assert all(small[key] == vals for key, vals in pilot.items())
    for key, terms in full.items():
        assert small.get(key, {}) == {k: v for k, v in terms.items() if k[1] <= 26}
    print(
        "PASS 8 local pilot modes and 54 modes through e^26 agree with higher truncation."
    )
    agg = sum_modes(full)
    reference = json.loads((base / "predictions.json").read_text())[
        "coefficients_by_power_of_e"
    ]
    blind = json.loads((base / "blind" / "predictions.json").read_text())[
        "coefficients"
    ]
    assert set(reference) == {"22", "24", "26"} and len(blind) == 14
    for i, v in reference.items():
        assert agg[9, int(i)] == Q(v) == Q(blind[i]), i
    print(
        "PASS all three recorded predictions, blinded multipoles and separated mode sums."
    )
    controls = b9_local.derive()
    b9_local.check(controls)
    # binomial series computed separately using rational arithmetic
    root = [Q(1)]
    for i in range(16):
        root.append(root[-1] * (i - Q(3, 2)) / (i + 1))
    for j, (p, q) in controls.items():
        for i in range(17):
            expect = Q(p.coeff(b9_local.x, i)) + sum(
                Q(q.coeff(b9_local.x, i - k)) * root[k] for k in range(i + 1)
            )
            assert agg[j, 2 * i] == expect, (j, 2 * i, agg[j, 2 * i], expect)
    print(
        "PASS 187 signed coefficients at spin orders 0 through 10 and e^0 through e^32."
    )
    for e in range(22, 33, 2):
        print("q^9 e^%d" % e, agg[9, e])
    return agg


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    compare()
