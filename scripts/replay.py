"""Run selected internal checks on disposable copies. See each README for the full protocol."""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

root = Path(__file__).resolve().parents[1]
tests = {
    "kerr": "sh publication/run.sh",
    "rossby": "python3 compare.py && python3 signed.py && python3 arithmetic.py && python3 demo/reproduce.py",
    "crystal": '(cd crystal/direct && python3 aggregate.py) && (cd crystal/study && for f in verify center filling cusp; do uv run --python 3.12 "$f.py" || exit 1; done)',
    "geodesic": "cd paper && tectonic paper.tex",
    "paths": "python3 compare.py && uv run --python 3.12 bounds.py && uv run --python 3.12 gauss.py",
}


for record in json.loads((root / "catalog.json").read_text()):
    if "replay" in record:
        assert record["id"] not in tests
        tests[record["id"]] = record["replay"]


def run(key):
    start = time.monotonic()
    env = dict(
        os.environ,
        OPENBLAS_NUM_THREADS="1",
        VECLIB_MAXIMUM_THREADS="1",
        OMP_NUM_THREADS="1",
        PYTHONDONTWRITEBYTECODE="1",
    )
    env.pop("PYTHONOPTIMIZE", None)
    out = root / "tmp" / "replay"
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as temp, (out / (key + ".log")).open("w") as log:
        d = shutil.copytree(root / "studies" / key, Path(temp) / key)
        r = subprocess.run(
            ["sh", "-ec", tests[key]],
            env=env,
            cwd=d,
            stdout=log,
            stderr=subprocess.STDOUT,
            check=False,
        )
        print(
            f"{key:12} {'FAIL' if r.returncode else 'PASS'} {time.monotonic() - start:.1f}s",
            flush=True,
        )
        return r.returncode


if __name__ == "__main__":
    selected = sys.argv[1:] or list(tests)
    if not set(selected).issubset(tests):
        sys.exit("Available targets: " + " ".join(tests))
    with ThreadPoolExecutor(max_workers=int(os.environ.get("JOBS", "2"))) as pool:
        sys.exit(int(any(list(pool.map(run, selected)))))
