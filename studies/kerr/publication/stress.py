"""Widen internal series cutoffs for four production spins and compare every residue."""

import tempfile, subprocess, shutil, json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

here = Path(__file__).resolve().parent
changes = {
    "jet.hpp": {"B = 42": "B = 49", "min(24, HI)": "min(28, HI)"},
    "kernel.hpp": {
        "l > 12": "l > 15",
        "min(s.N, 32)": "min(s.N, 38)",
        "min(s.N, 21)": "min(s.N, 26)",
        "j <= 72": "j <= 80",
        "j <= 29": "j <= 35",
        "h <= 8": "h <= 10",
    },
    "mst.hpp": {
        "min(N, 25)": "min(N, 29)",
        "runs < 29": "runs < 33",
        "r.val() >= 24": "r.val() >= 28",
        "rec().val() >= 23": "rec().val() >= 27",
    },
    "flux.hpp": {"min(41, l + 17)": "min(48, l + 21)"},
}


def main():
    if not __debug__:
        raise RuntimeError("Assertions required")
    archived = json.loads((here / "testdata" / "joint.json").read_text())
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        for source in [
            *sorted((here / "joint").glob("*.hpp")),
            here / "joint" / "run.cpp",
        ]:
            s = source.read_text()
            for old, new in changes.get(source.name, {}).items():
                assert s.count(old) == 1, old
                s = s.replace(old, new)
            (tmp / source.name).write_text(s)
        subprocess.run(
            [
                "c++",
                "-std=c++17",
                "-O3",
                "-DPRIME=709999981",
                "-DEM=4",
                "-DJMAX=44",
                "-DDEPTH=40",
                "run.cpp",
                "-o",
                "stress",
            ],
            cwd=tmp,
            check=True,
        )

        def solve(t):
            proc = subprocess.run(
                [str(tmp / "stress"), "2", "24", str(t), "7"],
                check=True,
                capture_output=True,
                text=True,
            )
            header, *lines = proc.stdout.splitlines()
            assert list(map(int, header.split())) == [709999981, t, 7, 4]
            expected = sum(
                (
                    archived[tab][str(t)]
                    for tab in ["rows", "slow", "angular", "angularSlow"]
                ),
                [],
            )
            assert len(expected) == 184
            assert [list(map(int, line.split())) for line in lines] == expected, t
            print("PASS all 920 entries at t =", t, flush=True)

        with ThreadPoolExecutor(max_workers=4) as pool:
            list(pool.map(solve, [102, -102, 145, -145]))


if __name__ == "__main__":
    main()
