"""Replay the inventory with C++17 and independently integrate physical ply intervals."""

import subprocess
from fractions import Fraction as F
from itertools import combinations, groupby, pairwise, permutations
from pathlib import Path
from tempfile import TemporaryDirectory

WORD = "0123023011011032123223033210122301033032321012302011011223031032"
BASE = "000111233223320132102310"


def examine(word):
    n = len(word)
    layers = word[::-1] + word
    # Unit thickness. Numerical isotropy requires equality for each orientation
    # of the interval integrals, which we compute directly as integers.
    powers = []
    for p in range(7):
        moments = [0] * 4
        for a, label in enumerate(layers, -n):
            moments[int(label)] += (a + 1) ** (p + 1) - a ** (p + 1)
        powers.append([F(x, p + 1) for x in moments])
    return powers


def control():
    # Independent enumeration without the fourth moment, on the smaller sizes.
    for n in (8, 16, 24):
        target = sum((2 * i + 1) ** 2 for i in range(n)) // 4
        masks = [
            sum(1 << i for i in selected)
            for selected in combinations(range(n), n // 4)
            if sum((2 * i + 1) ** 2 for i in selected) == target
        ]
        found = any(not (a | b) & c for a, b in combinations(masks, 2) if not a & b for c in masks)
        assert found == (n == 24)
    base = examine(BASE)
    assert all(len(set(row)) == 1 for row in base[:4])
    assert len(set(base[4])) > 1
    print("Conventional control: minimum 48. Its fourth moments differ:", *base[4])


def inventory():
    # N=2n. Equal cardinalities force n divisible by four. The sum
    # of j*(j-1)//2 must also be divisible by four.
    possible = [
        2 * n
        for n in range(1, 65)
        if n % 4 == 0 and sum(j * (j - 1) // 2 for j in range(1, n + 1)) % 4 == 0
    ]
    assert possible == list(range(16, 129, 16))
    source = Path(__file__).with_name("enumerate.cpp")
    with TemporaryDirectory(dir=source.parent) as tmp:
        program = Path(tmp).resolve() / "inventory"
        subprocess.run(["c++", "-std=c++17", "-O3", source, "-o", program], check=True)
        lines = subprocess.check_output([program], text=True).splitlines()
    rows = [list(map(int, r.split())) for r in lines[:8]]
    assert [x[0] for x in rows] == possible
    assert [x[1] for x in rows] == [0, 0, 0, 0, 22, 283, 4829, 169734]
    assert [x[2] for x in rows] == [0] * 7 + [29505]
    assert lines[8].split() == ["best", "4", "winners", "1", "word", WORD]
    hist = dict(tuple(map(int, r.split())) for r in lines[9:])
    assert sum(hist.values()) == 29505 and min(hist) == 4 and hist[4] == 1
    print("Plies / equal-moment groups / unlabelled partitions")
    print("\n".join(lines[:9]))


def independent_check():
    moments = examine(WORD)
    assert all(len(set(row)) == 1 for row in moments[:6])
    assert len(set(moments[6])) > 1
    full = WORD[::-1] + WORD
    assert max(len(list(g)) for _, g in groupby(full)) == 2
    scores = []
    for angles in permutations(range(4)):
        a = [angles[int(i)] for i in full]
        scores.append(sum(abs(x - y) == 2 for x, y in pairwise(a)))
    assert scores[0] == min(scores) == 8
    # One spatially varying scalar, 1+z^2/n^2, suffices to break the
    # conventional control's bending isotropy.
    for w in [BASE, WORD]:
        n = len(w)
        powers = examine(w)
        D = [powers[2][j] + powers[4][j] / n**2 for j in range(4)]
        imbalance = (max(D) - min(D)) / (sum(D) / 4)
        assert (imbalance == 0) == (w == WORD)
        print("Plies", 2 * n, "graded bending weight spread / mean", float(imbalance))
    print("Powers 0 through 5 agree. Sixth-power imbalance confirmed. Eight 90-degree interfaces.")


if __name__ == "__main__":
    control()
    independent_check()
    inventory()
