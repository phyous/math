# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0"]
# ///
"""Optional. Compile and compare one specified public reset implementation.

Pass the path to a local, separately obtained and inspected gk_reset.c from
soumya-84/gk_earthquake revision 7ccc28f3f2ae08dde9c57936d2ad51332749c95a.
The study does not download, bundle or by default execute external code.
"""

import csv
import hashlib
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

from check import catalog, engine, features

DIGEST = "fd22fdeddbe84a3459cb137c89dd9e56201fdaffce96312c43e45307b18e7189"


def main():
    data = Path(sys.argv[1]).read_bytes()
    if hashlib.sha256(data).hexdigest() != DIGEST:
        raise ValueError("Source does not match the tested revision")
    with TemporaryDirectory() as folder:
        tmp = Path(folder)
        (tmp / "reset.c").write_bytes(data)
        subprocess.run(
            ["cc", "-O2", "reset.c", "-lm", "-o", "reset"], cwd=tmp, check=True
        )
        for name, m, _, _ in catalog():
            out = tmp / name
            out.mkdir()
            with (out / "japan_new_energy.csv").open("w") as f:
                f.write("a,b,c,d,energy\n")
                for x in m:
                    f.write(f"1,1,1,1,{10.0 ** (1.5 * float(x)):.17g}\n")
            r = subprocess.run(
                ["../reset"], cwd=out, capture_output=True, check=True, text=True
            )
            assert r.stdout.count("reset at event") == sum(m >= 7.5)
            with (out / "japan_gk_reset.csv").open() as f:
                v = list(csv.DictReader(f))
            assert len(v) == len(m)
            assert all(int(d["Index"]) == i for i, d in enumerate(v))
            before, after, _ = engine(*features(m))
            for k, label in enumerate(["Gini", "Kolkata"]):
                scores = np.array([float(d[label]) for d in v])
                e = abs(scores - after[k]).max()
                misses = sum(abs(scores - before[k]) > 5.01e-7)
                print(
                    name,
                    len(v),
                    label,
                    "max same-row error",
                    e,
                    "differences from past",
                    misses,
                )
                assert e < 5.01e-7


if __name__ == "__main__":
    main()
