"""Checks for Euclidean branching supports, without external dependencies."""

from fractions import Fraction
from itertools import pairwise, product
from random import Random

# Horizontal coordinates count 3/4 units. Vertical depths count 1.
# A horizontal step of one per layer corresponds to v=3/4.
# Lengths below count quarter-units. All cones meet at integral nodes
# because x and t have the same parity at every input contact.
INF = 10**8


def intervals(contacts, H):
    n = len(contacts)
    tau = {
        (i, j): (contacts[j][0] + contacts[j][1] - contacts[i][0] + contacts[i][1]) // 2
        for i in range(n)
        for j in range(i, n)
    }
    cost = {(i, i): 0 for i in range(n)}
    split = {}
    for m in range(2, n + 1):
        for i in range(n + 1 - m):
            j = i + m - 1
            value, k = min((cost[i, k] + cost[k + 1, j], k) for k in range(i, j))
            split[i, j] = k
            if m > 2:
                assert split[i, j - 1] <= k <= split[i + 1, j]
            cost[i, j] = tau[i, j] + value
    best = [0]
    for j in range(n):
        best.append(
            min(
                best[i]
                + 4 * (H - tau[i, j])
                + 5 * (tau[i, j] + cost[i, j] - sum(t for x, t in contacts[i : j + 1]))
                for i in range(j + 1)
                if tau[i, j] <= H
            )
        )
    return best[-1]


def grid(contacts, H):
    # Independent shortest directed Steiner forest on the entire lattice.
    # No pair order, cone intersection rule or interval restriction.
    full = (1 << len(contacts)) - 1
    merges = {}
    for mask in range(1, full + 1):
        a = (mask - 1) & mask
        merges[mask] = []
        while a:
            if 2 * a < mask:
                merges[mask].append((a, mask ^ a))
            a = (a - 1) & mask
    sources = {p: 1 << i for i, p in enumerate(contacts)}
    xmin, xmax = contacts[0][0], contacts[-1][0]
    row = {}
    for t in range(H + 1):
        prev, row = row, {}
        for x in range(xmin, xmax + 1):
            val = [INF] * (full + 1)
            if (x, t) in sources:
                val[sources[x, t]] = 0
            for y in (x - 1, x, x + 1):
                if y in prev:
                    step = 4 + int(y != x)
                    for a, z in enumerate(prev[y]):
                        val[a] = min(val[a], z + step)
            for mask in range(1, full + 1):
                for a, b in merges[mask]:
                    val[mask] = min(val[mask], val[a] + val[b])
            row[x] = val
    # A common sink joins all plate attachments at zero cost.
    finish = [min(v[m] for v in row.values()) for m in range(full + 1)]
    for mask in range(1, full + 1):
        for a, b in merges[mask]:
            finish[mask] = min(finish[mask], finish[a] + finish[b])
    return finish[full]


def greedy(contacts, H):
    pts = list(contacts)
    length = 0
    while len(pts) > 1:
        pts.sort(key=lambda pt: (pt[1], pt[0]))
        x, t = pts.pop(0)
        when, x2, t2 = min(((abs(x - y) + t + z) // 2, y, z) for y, z in pts)
        assert when < H
        pts.remove((x2, t2))
        length += 5 * (2 * when - t - t2)
        pts.append((x + (when - t) * (1 if x2 > x else -1), when))
    return length + 4 * (H - pts[0][1])


def run():
    p = [(0, 2), (8, 0), (14, 0), (22, 2)]
    assert intervals(p, 32) == grid(p, 32) == 236 and greedy(p, 32) == 241
    print("Four contacts. Optimum 59, nearest merge 60.25, separate posts 124.")
    p = [(2 * i, 0) for i in range(8)]
    assert intervals(p, 24) == 188
    print("Eight contacts. Optimum 47, separate posts 192.")
    rng = Random(71)
    n = 0
    cases = []
    for gaps in product((2, 4, 6), repeat=3):
        pts = [(sum(gaps[:i]), 0) for i in range(4)]
        cases.extend((pts, h) for h in (1, 3, 8))
    while len(cases) < 220:
        pts = []
        x = t = 0
        for _ in range(rng.randrange(2, 7)):
            z = rng.randrange(4)
            x += abs(z - t) + 2 * rng.randint(1, 2)
            pts.append((x, z))
            t = z
        cases.append((pts, rng.randrange(4, 16)))
    for pts, h in cases:
        assert all((x + t) % 2 == 0 and t < h for x, t in pts)
        assert all(abs(t - s) < y - x for (x, t), (y, s) in pairwise(pts))
        assert intervals(pts, h) == grid(pts, h)
        n += 1
    print(n, "exact lattice forest checks across single and multiple attachments.")
    # v = 2. Move the left fork from (2,1) to (3,3/2).
    # The two collinear edges still total twice sqrt(5).
    # The remaining squared length strictly drops.
    assert 3 == 2 * Fraction(3, 2) and 1 == 2 * (2 - Fraction(3, 2))
    before = 2**2 + 1
    after = 1 + Fraction(3, 2) ** 2
    assert after < before
    print("Above the angular cutoff, squared edge length drops from", before, "to", after)


if __name__ == "__main__":
    run()
