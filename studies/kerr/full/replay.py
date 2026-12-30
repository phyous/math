"""Recompute archived batches locally in temporary directories and check every residue."""

import argparse, json, subprocess, sys, tempfile
from pathlib import Path

here = Path(__file__).resolve().parent
directories = ["solver", "expanded", "higher", "frontier", "energy"]
names = [
    "normal",
    "real",
    "complex",
    "atoms3",
    "atoms4",
    "atoms5",
    "spin11a",
    "spin11b",
    "spin11c",
    "front9",
    "front10",
    "front11",
    "energy12",
    "energy13",
    "energy14",
]


def replay(probe, workers):
    data = json.loads((here / "results" / (names[probe] + ".json")).read_text())
    assert data["probe"] == probe
    work = here / directories[probe // 3]
    cfg = {
        item[2:].split("=")[0]: item.split("=")[1]
        for item in data["cmd"]
        if item.startswith("-D")
    }
    shift = min(abs(int(t)) for t in data["rows"]) - 2
    with tempfile.TemporaryDirectory() as td:
        out = Path(td) / "new.json"
        cmd = [
            sys.executable,
            "sweep.py",
            str(data["prime"]),
            str(probe),
            "--half",
            cfg["EM"],
            "--shift",
            str(shift),
            "--count",
            str(len(data["rows"])),
            "--workers",
            str(workers),
            "--jet",
            cfg["JMAX"],
            "--depth",
            cfg["DEPTH"],
            "--output",
            str(out),
        ]
        subprocess.run(cmd, cwd=work, check=True)
        fresh = json.loads(out.read_text())
        for key in ["prime", "probe", "hashes", "rows", "slow"]:
            assert data.get(key) == fresh.get(key), (probe, key)
        print("PASS replay", probe, flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("probes", nargs="*", type=int)
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    for probe in args.probes or range(15):
        assert 0 <= probe < 15
        replay(probe, args.workers)
