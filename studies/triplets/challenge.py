# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Cross-check the contractions and thermal engine on full short chains.

No spatial transfer sectors or column representatives are used here.
For trials the tensors are shared, but we enumerate physical spin words.
For the temperature check use integral characteristic polynomials, Newton
sums and a single thermal exponential, independent of the rounded columns.
"""

import json
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import isqrt
from pathlib import Path

import thermal
import trial
from check import errors
from flint import fmpz_mat

ROOT = Path(__file__).resolve().parent
I2 = ((1, 0), (0, 1))
# Multiplication by 1, -1, exp(2 pi i/3), exp(pi i/2), each over Q.
PHASE = [I2, ((-1, 0), (0, -1)), ((0, -1), (1, -1)), ((0, -1), (1, 0))]


def physical(words):
    for col, word in enumerate(words):
        for j, x in enumerate(word):
            h = (j + 1) % len(word)
            y = word[h]
            if x * y:
                yield col, word, x * y, 0
            for direction in [-1, 1]:
                if abs(x + direction) <= 1 and abs(y - direction) <= 1:
                    out = list(word)
                    out[j] = x + direction
                    out[h] = y - direction
                    yield col, tuple(out), 1, direction if not h else 0


def trial_words(lengths):
    original = trial.LENGTHS
    trial.LENGTHS = lengths
    try:
        compact = trial.contractions(fmpz_mat)
    finally:
        trial.LENGTHS = original
    _, mats = trial.base()
    X = fmpz_mat(json.loads((ROOT / "defect.json").read_text()))
    for n, z in compact.items():
        marked = {}
        ground = {}
        for word in product([-1, 0, 1], repeat=n):
            if sum(word) not in (0, -1):
                continue
            A = mats[1 + word[0]]
            for a in word[1:]:
                A = A * mats[1 + a]
            if sum(word) == 0:
                ground[word] = int(trial.trace(A))
                assert not trial.trace(A * X)
            else:
                marked[word] = int(trial.trace(A * X))
                assert not trial.trace(A)

        def dot(a, b):
            return sum(x * b[w] for w, x in a.items())

        def apply(v):
            words = list(v)
            ret = {w: 0 for w in words}
            for i, w, c, _ in physical(words):
                ret[w] += c * v[words[i]]
            return ret

        assert dot(ground, ground) == z["norm"], "direct ground norm"
        assert dot(ground, apply(ground)) == n * z["bond"], "direct ground energy"
        H = apply(marked)
        for j in range(n):
            shifted = {w: marked[w[j:] + w[:j]] for w in marked}
            k = min(j, n - j)
            assert dot(marked, shifted) == z["G"][k], "direct marked norm"
            assert dot(H, shifted) == z["H"][k], "direct marked energy"
        # Floor negative integers towards minus infinity, including odd L.
        data = json.loads((ROOT / "finite_data.json").read_text())[str(n)]
        bits = max(0, 18 * n - 108)
        for field in ("norm", "bond"):
            assert (int(z[field]) >> bits) == data[field], "short chain diagonal floor"
        for field in ("G", "H"):
            assert [int(v) >> bits for v in z[field]] == data[field], (
                "short chain translated floor"
            )
        print(n, "exact spin word contractions matched", len(ground), len(marked))


def thermal_matrix(words, tw):
    location = {w: i for i, w in enumerate(words)}
    n = len(words[0])
    M = fmpz_mat(2 * len(words), 2 * len(words))
    for k in range(2 * len(words)):
        M[k, k] = 32 - 3 * n
    pos = PHASE[tw]
    neg = ((pos[1][1], -pos[0][1]), (-pos[1][0], pos[0][0]))
    for col, word, c, sign in physical(words):
        row = location[word]
        R = {0: I2, 1: pos, -1: neg}[sign]
        for i, j in product(range(2), repeat=2):
            M[2 * row + i, 2 * col + j] -= 2 * c * R[i][j]
    return M


def traces(M, J):
    # Reverse coefficients, omitting the leading 1 in Newton's identities.
    c = list(map(int, M.charpoly()))[::-1]
    d = M.nrows()
    assert c[0] == 1 and len(c) == d + 1
    T = [d]
    for k in range(1, J + 1):
        a = k * c[k] if k <= d else 0
        a += sum(c[i] * T[k - i] for i in range(1, min(k - 1, d) + 1))
        T.append(-a)
    assert all(x % 2 == 0 for x in T)
    return [x // 2 for x in T]


def full_time(n, tw, mean=2 * thermal.MEAN, J=540):
    groups = defaultdict(list)
    for w in product([-1, 0, 1], repeat=n):
        groups[sum(w)].append(w)
    T = [0] * (J + 1)
    for words in groups.values():
        t = traces(thermal_matrix(words, tw), J)
        T = [a + b for a, b in zip(T, t, strict=True)]
    assert T[0] == 3**n
    assert all(abs(s) <= 3**n * 32**k for k, s in enumerate(T)), "noncontractive moment"
    # Clear common 32^J J! denominator. Each term is exact.
    total = mass = 0
    w = 1
    for k in range(J, -1, -1):
        total += T[k] * mean**k * w * 32 ** (J - k)
        mass += mean**k * w
        w *= k
    value = Fraction(total, mass * 32**J)
    tail = Fraction(2 * 3 ** (mean + n), 2**J)
    return value - tail, value + tail


def thermals(last):
    records = json.loads((ROOT / "traces84.json").read_text())
    for row in records:
        n, t = row["n"], row["twist"]
        if n > last:
            continue
        a, b = full_time(n, t)
        root = isqrt(int(row["total"]))
        err, _ = errors(n, t)
        assert root > err and row["Q"] == 2**55
        low = Fraction((root - err) ** 2, row["Q"] ** 2)
        high = Fraction((root + 1 + err) ** 2, row["Q"] ** 2)
        assert low < a < b < high, "independent temperature interval missed"
        print(n, t, "full-time interval contained", float((high - low) / a))


if __name__ == "__main__":
    trial_words((4, 5, 6, 7))
    thermals(6)
