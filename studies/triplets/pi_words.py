# /// script
# requires-python = ">=3.12"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Short-chain, full-spin test of a virtual half turn and both trial charges."""

from pathlib import Path
from itertools import product
import json
from flint import fmpz_mat

import sharp_trial as short
from challenge import physical

HERE = Path(__file__).parent


def trial_test(neutral):
    d, A = short.base()
    X = fmpz_mat(json.loads((HERE / "defect.json").read_text()))
    if neutral:
        W = fmpz_mat(26, 26)
        for j in range(26):
            if d[j] < 0 and (j == 0 or d[j] < d[j - 1]):
                for k in range(-d[j]):
                    W[j + k + 1, j + k] = k + d[j]
        X = W * X - X * W
    D = fmpz_mat(26, 26)
    for i, a in enumerate(d):
        D[i, i] = 1 if a % 4 == 1 else -1
    assert D * X == (1 if neutral else -1) * X * D
    table = short.contractions(fmpz_mat, True, neutral, (4, 6))
    for n, row in table.items():
        phi = {}
        pure = {}
        for w in product((-1, 0, 1), repeat=n):
            if sum(w) not in (0, -1):
                continue
            B = D
            for x in w:
                B = B * A[x + 1]
            if sum(w) == 0:
                pure[w] = int(short.trace(B))
            if sum(w) == (0 if neutral else -1):
                # Tr(D X A_0 ... A_{n-1}) using D X = ± X D.
                phi[w] = int(short.trace(X * B)) * (1 if neutral else -1)

        def dot(v, u):
            return sum(u[w] * v[w] for w in v)

        def move(v, j):
            return {w: v[w[j:] + w[:j]] * (1 - 2 * (sum(w[:j]) % 2)) for w in v}

        def ham(v):
            words = list(v)
            ans = {w: 0 for w in words}
            for i, w, s, t in physical(words):
                ans[w] += s * v[words[i]] * (-1 if t else 1)
            return ans

        assert dot(pure, pure) == row["norm"], "twisted ground norm"
        assert dot(pure, ham(pure)) == n * row["bond"], "twisted ground energy"
        assert pure == move(pure, 1)
        H = ham(phi)
        for j in range(n + 1):
            k = min(j, n - j)
            sign = -1 if not neutral and j > n // 2 else 1
            image = move(phi, j)
            assert ham(image) == move(H, j)
            assert dot(phi, image) == sign * row["G"][k], "twisted trial norm"
            assert dot(H, image) == sign * row["H"][k], "twisted trial energy"
        print(n, "neutral" if neutral else "charged", "matched", len(phi), "spin words")


if __name__ == "__main__":
    trial_test(False)
    trial_test(True)
