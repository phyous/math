# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0", "scipy==1.18.1", "python-flint==0.9.0"]
# ///
"""Use exact link traces to challenge a prediction for the complex zeros.
Compile with Clang/GCC supporting unsigned __int128."""

from pathlib import Path
import subprocess, tempfile, math
from flint import fmpz_poly, ctx

ctx.dps = 45
with tempfile.TemporaryDirectory() as tmp:
    exe = Path(tmp) / "test"
    subprocess.run(
        ["c++", "-O3", "-std=c++17", str(Path(__file__).with_suffix(".cpp")), "-o", str(exe)],
        check=True,
    )
    text = subprocess.check_output([str(exe)], text=True)
tr = {}
for row in text.splitlines():
    w, j, *v = map(int, row.split())
    assert len(v) == w
    tr[w, j] = v


def grid(w, l):
    # Invert the triangular matrix of Eq. 2 in the paper.
    coef = [0] * (w + 1)
    for j in reversed(range(w + 1)):
        coef[j] = tr[w, j][l - 1] - sum(
            coef[i] * math.comb(i, (i - j) // 2) for i in range(j + 1, w + 1)
        )
    assert all(c >= 0 for c in coef) and coef[-1] == 1
    assert sum(coef) == 2 ** ((2 * w - 1) * l)
    if (w, l) == (3, 3):
        assert coef == [20476, 12090, 201, 1]
    return fmpz_poly(coef)


for w in range(1, 9):
    for l in range(1, w + 1):
        f = grid(w, l)
        roots = f.complex_roots()
        assert sum(k for z, k in roots) == w
        if w != l and w != 2 * l:
            continue
        r = sorted([z for z, k in roots for _ in range(k)], key=lambda z: float(abs(z)))
        nr = [z for z in r if z.imag != 0]
        for z in nr:
            assert abs(z.imag) > 0
        if w == l and w >= 3:
            assert len(nr) == 2 and abs(nr[0]) > 10 ** (w - 2)
            assert r[0].real > -2 and r[0].real < -1
            if w >= 4:
                assert abs(r[0]) > previous[0] and abs(nr[0]) > previous[1]
            previous = (abs(r[0]), abs(nr[0]))
        print(
            w,
            l,
            "real",
            len(r) - len(nr),
            "first nonreal modulus",
            round(float(abs(nr[0])), 5) if nr else "none",
            "roots",
            *[complex(round(float(z.real), 5), round(float(z.imag), 5)) for z in r],
        )
