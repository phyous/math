# /// script
# requires-python = ">=3.12"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Recompute the finite-table enclosures from integer contractions."""

import json
from pathlib import Path
import trial

ROOT = Path(__file__).resolve().parent
LENGTHS = tuple(range(4, 132))


def compress(data):
    out = {}
    for n in LENGTHS:
        r = data[n]
        scale = 2 ** max(0, 18 * n - 108)
        out[str(n)] = {
            "norm": int(r["norm"]) // scale,
            "bond": int(r["bond"]) // scale,
            "G": [int(a) // scale for a in r["G"]],
            "H": [int(a) // scale for a in r["H"]],
        }
    return out


def main():
    trial.LENGTHS = LENGTHS
    rows = compress(trial.contractions(trial.fmpz_mat))
    assert rows == json.loads((ROOT / "finite_data.json").read_text()), (
        "integer floor replay mismatch"
    )
    print(len(rows), "rows reproduced")


if __name__ == "__main__":
    main()
