"""Compare every regenerated ordered pair coefficient from a scratch directory."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main():
    want = json.loads((ROOT / "pairdata.json").read_text())
    assert sum(k.startswith("m_") for k in want) == 33
    assert sum(k.startswith("p_") for k in want) == 96 and len(want) == 129
    for key, row in want.items():
        actual = json.loads(Path(key + ".json").read_text())
        if len(row) == 2:
            prefix, length, j, r, t = key.split("_")
            assert prefix == "m" and length == "112" and (j == "0" or r == t)
            # Older real-only rows omit the two imaginary zeros.
            row = row + [0, 0]
            if len(actual) == 2:
                actual = actual + [0, 0]
        assert len(row) == 4 and row == actual, key
    print("All 33 pair entries and 96 ordered components matched.")


if __name__ == "__main__":
    main()
