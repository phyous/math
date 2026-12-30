"""Compare the projected time-domain integral directly with B9 at selected real e."""

from pathlib import Path
from fractions import Fraction
import subprocess, tempfile, json

here = Path(__file__).resolve().parent


def main():
    if not __debug__:
        raise RuntimeError("Assertions required")
    row = json.loads((here.parent / "family" / "leading.json").read_text())["L"][9]

    def exact(e):
        x = e * e

        def val(s):
            return sum(float(Fraction(q)) * x**j for j, q in enumerate(row[s]))

        return val("P") + (1 - x) ** 1.5 * val("Q")

    with tempfile.TemporaryDirectory() as td:
        exe = str(Path(td) / "orbit")
        subprocess.run(
            ["c++", "-O3", "-std=c++17", str(here / "orbit.cpp"), "-o", exe], check=True
        )
        for e in (0.1, 0.5, 0.9, 0.97, 0.99, 0.999):
            grids = (
                (128, 256)
                if e < 0.95
                else (
                    (256, 512)
                    if e < 0.99
                    else ((512, 1024) if e == 0.99 else (2048, 4096))
                )
            )
            expected = exact(e)
            for n, a, r in zip(grids, (64, 96), (0.28, 0.32)):
                got, imag = map(
                    float,
                    subprocess.check_output(
                        [exe, str(e), str(r), str(a), str(n)], text=True
                    ).split(),
                )
                error = abs(complex(got - expected, imag)) / abs(expected)
                print(
                    f"{e:.3f} {n:4} {a:2} {r:.2f} {got:.12f} {expected:.12f} {error:.3g}",
                    flush=True,
                )
                assert error < 2e-8


if __name__ == "__main__":
    main()
