"""Standalone driver. Uses only the C++ fixed-spin solver. Takes no reference data."""

import argparse, hashlib, json, time, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

p = argparse.ArgumentParser()
p.add_argument("prime", type=int)
p.add_argument("probe", type=int)
p.add_argument("--workers", type=int, default=6)
p.add_argument("--count", type=int, default=30)
p.add_argument("--half", type=int, default=3)
p.add_argument("--jet", type=int, default=38)
p.add_argument("--depth", type=int, default=34)
p.add_argument("--shift", type=int, default=0)
p.add_argument("--output", type=Path, required=True)
opts = p.parse_args()
t0 = time.monotonic()


def solve(t):
    start = time.monotonic()
    r = subprocess.run(
        [exe, "2", "24", str(t), str(opts.probe)], capture_output=True, text=True
    )
    if r.returncode:
        raise RuntimeError((t, r.stderr, r.returncode))
    header, *rows = r.stdout.splitlines()
    assert list(map(int, header.split())) == [opts.prime, t, opts.probe, opts.half]
    values = [list(map(int, v.split())) for v in rows]
    assert len(values) == 184 and all(len(v) == opts.half + 1 for v in values)
    print("point", t, "in", round(time.monotonic() - start, 2), "s", flush=True)
    return t, values


with tempfile.TemporaryDirectory() as td:
    exe = str(Path(td) / "fixed")
    cmd = [
        "c++",
        "-std=c++17",
        "-O3",
        f"-DPRIME={opts.prime}",
        f"-DEM={opts.half}",
        f"-DJMAX={opts.jet}",
        f"-DDEPTH={opts.depth}",
        "run.cpp",
    ]
    subprocess.run(cmd + ["-o", exe], check=True)
    files = [*Path(".").glob("*.hpp"), Path("run.cpp"), Path("sweep.py")]
    hashes = {str(f): hashlib.sha256(f.read_bytes()).hexdigest() for f in files}
    pts = [
        (1 if j % 2 == 0 else -1) * (2 + j // 2 + opts.shift) for j in range(opts.count)
    ]
    with ThreadPoolExecutor(max_workers=opts.workers) as pool:
        values = dict(pool.map(solve, pts))
    data = dict(
        prime=opts.prime,
        probe=opts.probe,
        cmd=cmd,
        hashes=hashes,
        rows={t: v[:46] for t, v in values.items()},
        slow={t: v[46:92] for t, v in values.items()},
        angular={t: v[92:138] for t, v in values.items()},
        angularSlow={t: v[138:] for t, v in values.items()},
        seconds=time.monotonic() - t0,
    )
    opts.output.write_text(json.dumps(data, indent=1) + "\n")
    print("Completed", len(pts), "fixed-spin fluxes in", data["seconds"], "s")
