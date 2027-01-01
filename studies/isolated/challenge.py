"""Exact checks of an interacting bound pair on odd periodic rings, p = 0."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations

LINE = F(50, 3)
WEIGHT = F(8, 9)


def graph(length):
    """Build H from single-site moves, then restrict to normalized translation orbits."""
    m = length // 2
    assert length == 2 * m + 1
    pairs = list(combinations(range(length), 2))

    def sep(x, y):
        return min((x - y) % length, (y - x) % length) - 1

    assert Counter(sep(*p) for p in pairs) == Counter({k: length for k in range(m)})
    agg = [[F() for _ in range(m)] for _ in range(m)]
    for x, y in pairs:
        i = sep(x, y)
        agg[i][i] += 20 - 3 * (i == 0)
        for a, b in [(x, y), (y, x)]:
            for delta in (-1, 1):
                v = (a + delta) % length
                if v != b:
                    agg[i][sep(b, v)] -= F(1, 2)
    diag = [17] + [20] * (m - 2) + [19]
    for i in range(m):
        for j in range(m):
            assert agg[i][j] / length == (
                diag[i] if i == j else -int(abs(i - j) == 1)
            ), "orbit matrix"
    return diag


def below(diag, x):
    """Sylvester on the complementary block and then on the full matrix."""
    a, b = 1, diag[-1] - x
    assert b > 0
    for t in reversed(diag[1:-1]):
        a, b = b, (t - x) * b - a
        assert b > 0
    return (diag[0] - x) * b - a > 0


def intensity(diag, x):
    # The first component is one. Use ratios starting at the distant end.
    v = F(0)
    ratios = []
    for d in reversed(diag[1:]):
        assert d - x - v > 1
        v = 1 / (d - x - v)
        ratios.append(v)
    norm = F(1)
    for ratio in ratios:
        norm = 1 + ratio**2 * norm
    return 1 / norm


def verify():
    last = F(1)
    rows = []
    for n in range(9, 62, 2):
        diag = graph(n)
        lo, hi = F(16), F(17)
        assert below(diag, lo) and not below(diag, hi)
        for _ in range(132):
            mid = (lo + hi) / 2
            if below(diag, mid):
                lo = mid
            else:
                hi = mid
        a, b = LINE - hi, LINE - lo
        z = F(1, 3**n)
        assert 0 < a < b < last and 21 * z < a and b < 22 * z, "energy convergence"
        last = a
        # All the positive backwards ratios increase with energy.
        wlow, whigh = intensity(diag, hi), intensity(diag, lo)
        assert 0 < wlow <= whigh < 1
        assert WEIGHT - 8 * n * z < wlow and whigh < WEIGHT - 4 * n * z, (
            "weight convergence"
        )
        rows.append((n, float(a), float(wlow - WEIGHT)))
    for n, e, w in rows[::4]:
        print(f"length {n}, energy deficit {e:.9g}, change in pair weight {w:.9g}")
    print(len(rows), "odd rings checked by exact arithmetic")


if __name__ == "__main__":
    verify()
