"""Local regeneration and comparison of the four new batches. No network needed."""

import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
batches = {
    "eccA": ("expanded", 999999937, 3, 32, 20, 51, 32, 26),
    "eccB": ("expanded", 909999997, 4, 30, 20, 67, 32, 26),
    "eccC": ("expanded", 809999989, 5, 32, 20, 82, 32, 26),
    "joint": ("joint", 709999981, 7, 88, 4, 100, 38, 34),
}


def run(name, workers):
    folder, prime, probe, number, half, shift, jet, depth = batches[name]
    cwd = here / "joint" if folder == "joint" else here.parent / "full" / folder
    with tempfile.TemporaryDirectory() as td:
        result = Path(td) / "fresh.json"
        subprocess.run(
            [
                sys.executable,
                "sweep.py",
                str(prime),
                str(probe),
                "--workers",
                str(workers),
                "--count",
                str(number),
                "--half",
                str(half),
                "--shift",
                str(shift),
                "--jet",
                str(jet),
                "--depth",
                str(depth),
                "--output",
                str(result),
            ],
            cwd=cwd,
            check=True,
        )
        fresh = json.loads(result.read_text())
        archived = json.loads((here / "testdata" / (name + ".json")).read_text())
        for obj in [archived, fresh]:
            del obj["seconds"]
        assert fresh == archived, name
        print("PASS", name, number, "points")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--workers", type=int, default=4)
    p.add_argument("--batch", choices=batches)
    args = p.parse_args()
    for name in [args.batch] if args.batch else batches:
        run(name, args.workers)
