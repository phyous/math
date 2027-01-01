"""Independent area-based replay. Only the integer price table is shared."""

import ast
import base64
import lzma
import subprocess
import tempfile
from fractions import Fraction
from pathlib import Path


def main():
    local = Path(__file__).resolve().parent
    tree = ast.parse((local / "check.py").read_text())
    (packed,) = [
        ast.literal_eval(node.value)
        for node in tree.body
        if isinstance(node, ast.Assign)
        and any(isinstance(a, ast.Name) and a.id == "CAP" for a in node.targets)
    ]
    data = lzma.decompress(base64.b64decode(packed))
    assert len(data) == 576 * 577 * 2
    with tempfile.TemporaryDirectory() as d:
        exe = Path(d) / "areas"
        subprocess.run(
            ["c++", "-std=c++17", "-O3", local / "areas.cpp", "-o", exe], check=True
        )
        subprocess.run([exe], input=data, check=True)
    gap = Fraction("0.87734522167395187149") - Fraction(279416584397, 318504960000)
    scale = Fraction("7.7208")
    threshold = Fraction(1, 4000000)
    assert gap > Fraction("0.00006976")
    assert gap / scale > Fraction("0.000009")
    freq = (gap - 4 * threshold) / scale - 16 * threshold
    assert freq > Fraction("0.0000048")
    variance = (gap / (8 * Fraction("4.1354"))) ** 2
    assert variance > Fraction(44, 10**13)
    print("Gap", gap, "tolerance event bound", freq, "variance bound", variance)


if __name__ == "__main__":
    main()
