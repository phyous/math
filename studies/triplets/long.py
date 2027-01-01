# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Check the length-256 contraction row using §3 tensors.
Default uses real balls. --integers uses integer contractions instead and
can take substantially longer and use more memory.
"""

from pathlib import Path
import argparse
import json

from flint import arb_mat, ctx, fmpz_mat
import trial

ROOT = Path(__file__).resolve().parent


def rebuild(integers):
    ctx.prec = 416
    trial.LENGTHS = (256,)
    row = trial.contractions(fmpz_mat if integers else arb_mat)[256]
    scale = 2 ** (18 * 256 - 108)

    def one(x):
        if integers:
            return int(x) // scale
        y = (x / scale).floor().unique_fmpz()
        assert y is not None, "increase the working precision"
        return int(y)

    result = {
        k: [one(x) for x in v] if isinstance(v, list) else one(v)
        for k, v in row.items()
    }
    return {"256": result}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--integers", action="store_true")
    records = json.loads((ROOT / "reserve256.json").read_text())
    assert rebuild(parser.parse_args().integers) == records, "scaled contractions"
    print("Length 256 matched")


if __name__ == "__main__":
    main()
