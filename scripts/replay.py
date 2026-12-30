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
    "antennas": "python3 verify.py && (cd census && python3 reliability.py) && (cd experiment && uv run --python 3.12 validate.py)",
    "pulses": "python3 verify.py && python3 blocks.py && uv run --python 3.12 benchmark.py",
    "rossby": "python3 compare.py && python3 signed.py && python3 arithmetic.py && python3 demo/reproduce.py",
    "crystal": '(cd crystal/direct && python3 aggregate.py) && (cd crystal/study && for f in verify center filling cusp; do uv run --python 3.12 "$f.py" || exit 1; done)',
    "geodesic": "cd paper && tectonic paper.tex",
    "flight": "uv run --python 3.12 test.py && uv run --python 3.12 regimes.py && uv run --python 3.12 adversary.py",
    "echo": "python3 geometry.py && uv run --python 3.12 classify.py && uv run --python 3.12 ramification.py && uv run --python 3.12 independent.py && uv run --python 3.12 certify.py && uv run --python 3.12 experiment.py && uv run --python 3.12 counter.py && uv run --python 3.12 steer.py",
    "cell": "python3 certificate.py && python3 test_exact.py && node verifywidget.cjs",
    "waves": "uv run --python 3.12 proof.py && uv run --python 3.12 independent.py && uv run --python 3.12 numeric.py && python3 shells.py && uv run --python 3.12 scan.py",
    "paths": "python3 compare.py && uv run --python 3.12 bounds.py && uv run --python 3.12 gauss.py",
    "ring": "python3 frob.py && uv run --python 3.12 check.py && python3 stats.py",
    "cavity": "c++ -O3 -std=c++17 -shared -fPIC bessel.cpp -o bessel.so && uv run --python 3.12 controls.py && uv run --python 3.12 detector.py && uv run --python 3.12 detector.py --holdout",
    "sky": "python3 exact.py && uv run --python 3.12 broad.py && uv run --python 3.12 direct.py && uv run --python 3.12 attack.py",
    "spin": "uv run --python 3.12 polynomial.py && python3 check.py && uv run --python 3.12 motion.py",
    "photon": "uv run --python 3.12 pair.py && uv run --python 3.12 bounded.py && uv run --python 3.12 essential.py && uv run --python 3.12 inverse.py && python3 calibration.py && python3 quickcheck.py",
    "cadence": "python3 survey.py && uv run --python 3.12 compare.py && uv run --python 3.12 second.py && uv run --python 3.12 blocks.py && uv run --python 3.12 catalogue.py && uv run --python 3.12 popcheck.py && uv run --python 3.12 ranges.py && uv run --python 3.12 ranges.py --check && python3 threshold.py",
    "billiards": "python3 exact.py && uv run --python 3.12 certify.py && uv run --python 3.12 finite_bound.py && python3 profiles.py && uv run --python 3.12 cross_window.py && uv run --python 3.12 signs.py && python3 rational_rate.py && python3 precision.py",
    "roman": "python3 check.py",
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
