"""Compare the signed B9 formula with Brian Jordan's public non-blind calculation.

Numerical source for the two additional terms and the first 21 comparisons:
https://github.com/dexes-org/skydex/blob/9b9cd706ecd8d8ae8658e5cd13e5c663642a093a/findings/followups/kerr-flux-b9/code/independent-ode-check-e44-and-slow-21-branch/b9.csv
The original paper and the frozen predictions are untouched. This is a
comparison of coefficients, not a replay of the external physical solver.
"""

import json
from fractions import Fraction as Q
from pathlib import Path


def expand(last=22):
    # Equations 2 and 3 of the paper. The series variable is eccentricity squared.
    p = [
        -Q(45115, 48),
        -Q(162765, 32),
        -Q(887113, 256),
        -Q(83933, 192),
        Q(569857, 4096),
        Q(134193, 4096),
        -Q(15, 1024),
    ]
    q = [Q(45115, 48), Q(34535, 16), Q(82303, 128), Q(37851, 512), Q(18573, 2048)]
    weights = [Q(1)]
    for i in range(1, last + 1):
        weights.append(weights[-1] * Q(2 * i - 5, 2 * i))
    return [
        (p[j] if j < len(p) else 0) + sum(a * weights[j - i] for i, a in enumerate(q) if j >= i)
        for j in range(last + 1)
    ]


def check():
    archive = Path(__file__).resolve().parents[1] / "studies/kerr/publication/forecast.json"
    frozen = [Q(x) for x in json.loads(archive.read_text())["L9"]]
    predicted = expand()
    assert len(frozen) == 21 and predicted[:21] == frozen
    assert predicted[11] == Q(107157425, 16777216)
    assert predicted[21:] == [Q(8786501872075, 8796093022208), Q(30949232592855, 35184372088832)]
    print("Kerr B9, signed e22, e42 and e44:", *(predicted[i] for i in (11, 21, 22)))
    return predicted


if __name__ == "__main__":
    check()
