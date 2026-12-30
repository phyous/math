"""Cyclic sports scheduling certificates. Python 3.11+, standard library."""

from collections import Counter
from itertools import combinations, pairwise, permutations
from pathlib import Path


def parse(n):
    lines = (Path(__file__).resolve().parent / f"league{n}.txt").read_text().splitlines()
    rounds = [
        [tuple(int(k) - 1 for k in game.split("-")) for game in line.split()] for line in lines
    ]
    assert len(rounds) == n - 1
    assert all(sorted(t for pair in R for t in pair) == list(range(n)) for R in rounds)
    assert sorted(tuple(sorted(pair)) for R in rounds for pair in R) == list(
        combinations(range(n), 2)
    )
    return rounds


def cap(m):
    """Exact weighted cut capacity for a minimum-break league."""

    def loss(r, c):
        return max(0, 3 * abs(m - 2 * r - c) - m - c)

    f0 = sum(loss(r, 0) for r in range(m))
    f1 = sum(loss(r, 1) for r in range(m))
    return 4 * m**3 - 2 * ((m - 1) * f0 + m * f1)


def dual(m, i, j):
    """Use the two prescribed thresholds for multiplicities 1 and 2."""
    assert 0 <= i < j <= m
    den = j - i
    A = 3 * den + 2 * i
    n = 2 * m
    value = A * n * (n - 1) - 2 * cap(m)
    for d in range(1, m + 1):
        t = A - 2 * d
        z = max(0, (t + den) // (2 * den))
        phi = z * t - z * z * den
        assert phi == max(k * t - k * k * den for k in range(n + 1))
        value -= n * (1 + (d < m)) * phi
    # A sum of squares has the same parity as the sum of its terms.
    return 2 * (-((-value) // (2 * den)))


def audit(n):
    m, L = n // 2, n - 1
    R = parse(n)
    opp = [[0] * n for _ in range(L)]
    signs = []
    for t, games in enumerate(R):
        homes = set()
        for a, b in games:
            opp[t][a] = b
            opp[t][b] = a
            homes.add(a)
        signs.append(homes)
    breaks = [n - len(a ^ b) for a, b in pairwise(signs)]
    assert breaks[0] == breaks[-1] == 0
    assert sum(breaks) == n - 2
    # Count by each bridge's opponents. Recount by following two matches.
    C = Counter((A[t], B[t]) for t in range(n) for A, B in pairwise(opp + opp[:1]))
    alt = Counter((i, B[A[i]]) for i in range(n) for A, B in pairwise(opp + opp[:1]))
    assert C == alt and sum(C.values()) == n * L and all(i != j for i, j in C)
    value = sum(x * x for x in C.values())
    # Order teams by sign at start, then by first cyclic break.
    time = [
        next(t for t in range(1, L + 1) if (i in signs[t - 1]) == (i in signs[t % L]))
        for i in range(n)
    ]
    teams = sorted(range(n), key=lambda i: (i in signs[0], time[i]))
    pos = [teams.index(i) for i in range(n)]
    weighted = sum(
        min(abs(pos[i] - pos[j]), n - abs(pos[i] - pos[j])) * v for (i, j), v in C.items()
    )
    split = 0
    loss_floor = 0
    for p in range(m):
        Q = set(teams[p : p + m])
        count = sum(v for (i, j), v in C.items() if (i in Q) != (j in Q))
        changes = 0
        for t in range(L):
            A, B = opp[t], opp[(t + 1) % L]
            X = {i for i in range(n) if (i in Q) != (A[i] in Q)}
            Y = {i for i in range(n) if (i in Q) != (B[i] in Q)}
            U = signs[t]
            V = set(range(n)) - signs[(t + 1) % L]
            h = len(U ^ V) // 2
            assert h in (0, 1)
            s = abs(len(Q & U) + len(Q & V) - m)
            bound = max(0, 3 * s - m - h)
            assert len(X & Y) >= bound
            changes += len(X ^ Y)
            loss_floor += bound
        assert changes == count
        split += count
    assert weighted == split <= cap(m) == 4 * m**3 - 2 * loss_floor
    print(
        n,
        "teams,",
        sum(breaks),
        "breaks, score",
        value,
        "weighted cut sum",
        weighted,
        "upper bound",
        cap(m),
    )
    return value


def local():
    """Test the intersection bound independently of a season ordering.
    For eight teams take all two-round choices, including many that cannot
    be embedded in a full season. Quotient out the first round by relabeling.
    """
    n, m = 8, 4
    V = set(range(n))
    a = set(range(m))
    A = [(i, i + m) for i in range(m)]
    cnt = 0
    for Q0 in combinations(range(n), m):
        Q = set(Q0)
        X = {p for i, j in A if (i in Q) != (j in Q) for p in (i, j)}
        for b0 in combinations(range(n), m):
            b = set(b0)
            h = len(a ^ b) // 2
            s = abs(len(Q & a) + len(Q & b) - m)
            for arr in permutations(V - b):
                B = list(zip(b0, arr))
                Y = {p for i, j in B if (i in Q) != (j in Q) for p in (i, j)}
                assert len(X & Y) >= max(0, 3 * s - m - h)
                cnt += 1
    print("Two-round adversarial cases:", cnt)


if __name__ == "__main__":
    local()
    for n, target, published in [(14, 372, 382), (16, 514, 526), (18, 688, 744), (20, 896, 1172)]:
        assert audit(n) == target < published
    assert dual(10, 2, 9) == 484
    print("20-team lower bound via integer dual:", dual(10, 2, 9))
