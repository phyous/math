"""Recompute the largest batch and compare with saved fleet outputs, ignoring timing."""

import argparse
import json
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory


def rows(path):
    content = json.loads(path.read_text())
    assert content["half_order"] == 16 and content["spin_max"] == 10
    result = {(x["m"], x["n"]): x["terms"] for x in content["rows"]}
    assert len(result) == len(content["rows"])
    return result


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be active")
    parser = argparse.ArgumentParser()
    parser.add_argument("--workers", type=int, default=4)
    opts = parser.parse_args()
    root = Path(__file__).resolve().parent
    stored = rows(root / "results" / "extended1.json") | rows(
        root / "results" / "extended2.json"
    )
    with TemporaryDirectory() as tmp:
        fresh = Path(tmp) / "fresh.json"
        subprocess.run(
            [
                sys.executable,
                str(root / "harmonics" / "modes.py"),
                "--half-order",
                "16",
                "--workers",
                str(opts.workers),
                "--output",
                str(fresh),
            ],
            check=True,
        )
        got = rows(fresh)
        assert len(got) == 66 and got == stored
        print("PASS all 66 modes exactly reproduce the stored fleet calculations")
