"""Rebuild the four-twist integer totals with Priyam Awasthi's engine.

Only the exact integer totals and metadata are compared. The trace enclosures,
finite-precision checks and subsequent spectral bounds are in check.py.
"""

from pathlib import Path
from fractions import Fraction as F
from math import factorial
import argparse
import hashlib
import json
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent
QUANTUM = 1 << 55
STEPS = 280
MEAN = 84


def weights():
    c = [F(MEAN**j, factorial(j)) for j in range(STEPS + 1)]
    s = sum(c)
    u = [int(QUANTUM * p / s) for p in c]
    while u and u[-1] == 0:
        u.pop()
    assert len(u) == 172 and sum(u) <= QUANTUM and 2 * QUANTUM * 3**MEAN < 2**STEPS
    return u


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--threads", type=int, default=2, choices=range(1, 33))
    ap.add_argument("--through", type=int, default=12, choices=range(4, 13))
    ap.add_argument("--width", type=int, default=16, choices=(8, 16, 32, 64))
    args = ap.parse_args()
    cpp = ROOT / "quarter_engine.cpp"
    assert (
        hashlib.sha256(cpp.read_bytes()).hexdigest()
        == "c7c01f2d91d363a87779de69b4d261baabde385328ff2d5b9c2c378c65f4c90a"
    )
    u = weights()
    got = []
    with tempfile.TemporaryDirectory() as w:
        wd = Path(w)
        engine = wd / "engine"
        subprocess.run(
            ["c++", "-std=c++20", "-O3", "-pthread", str(cpp), "-o", str(engine)],
            check=True,
        )
        coeffs = wd / "coeffs"
        coeffs.write_text("".join(str(x) + "\n" for x in u))

        for n in range(4, args.through + 1):
            for t in range(4):
                line = subprocess.check_output(
                    [
                        str(engine),
                        str(n),
                        str(t),
                        str(coeffs),
                        str(args.threads),
                        str(args.width),
                    ]
                )
                z = json.loads(line)
                assert (
                    z["n"] == n
                    and z["twist"] == t
                    and z["multiplicity_sum"] == 3**n
                    and z["maximum_coordinate_row_l1"] <= 80
                )
                z.update(
                    Q=QUANTUM, J=STEPS, beta=str(F(MEAN, 8)), last_nonzero=len(u) - 1
                )
                got.append(z)
    expected = json.loads((ROOT / "traces84.json").read_text())
    assert got == [x for x in expected if x["n"] <= args.through], (
        "thermal replay disagrees"
    )
    print(f"{len(got)} thermal totals and metadata matched")


if __name__ == "__main__":
    main()
