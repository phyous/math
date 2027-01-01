"""Separate test of the two-threshold lemma with short, adversarial schedules.

Track one tier embedded in a color. Generate ranks using the change in a
minimum spanning tree cost when specified terminals are linked at zero.
The graph need not come from an actual arrival history: we allow any of
one link per earlier move and any lower or higher competing scores.
All quantities are integers; s=1024, lambda*s=2, a*s=8.
"""

from collections import Counter
from itertools import combinations
from random import Random

S = 1024
N = 6
rng = Random(772095)
stats = Counter()


def mst(free, edges):
    # Lift all positive weights into [2,1024]. For a link of zero
    # original cost use the lower endpoint 2. Outside this interval
    # the cost difference is zero in the threshold integral.
    dist = [[S] * N for _ in range(N)]
    for price, x, y in edges:
        dist[x][y] = dist[y][x] = max(2, min(price, S))
    for group in free:
        for x, y in combinations(group, 2):
            dist[x][y] = dist[y][x] = 2
    left = set(range(1, N))
    best = list(dist[0])
    total = 0
    while left:
        u = min(left, key=best.__getitem__)
        left.remove(u)
        total += best[u]
        for i in left:
            best[i] = min(best[i], dist[u][i])
    return total


def simulate():
    # In a star, substituting links among already connected leaves
    # can invalidate an otherwise profitable selected connection.
    price = rng.randint(540, 980)
    edges = [(price, i, 0) for i in range(1, N)]
    groups = list(combinations(range(N), 3))
    rng.shuffle(groups)
    groups = groups[:5]
    standalone = 2 * (price - 2)
    costs = [standalone - rng.randint(41, 180) for _ in groups]
    costs[0] = price - 2 - 32 + rng.randint(8, 15)
    # One abstract cost is deliberately close to a removal threshold.
    # It need not arise from a physical optimum in this metric.
    pool = list(combinations(range(N), 2))
    pool += [(k, 0) for k in range(1, N)]
    external = set()
    selected = 0
    steps = []
    old = None
    # One external change before each short block of slots. Empty
    # changes count too. Other tiers can win ties at the same score.
    for time in range(11):
        if time and rng.randrange(3):
            external ^= {rng.choice(pool)}
        base = mst(external, edges)
        gain = []
        potential = []
        for mask in range(32):
            choices = [i for i in range(5) if mask >> i & 1]
            g = base - mst(list(external) + [groups[i] for i in choices], edges)
            gain.append(g)
            potential.append(g - sum(costs[i] + 32 for i in choices))
        if old is not None:
            assert max(abs(a - b) for a, b in zip(old, potential, strict=True)) <= S
        old = potential
        for _ in range(rng.randint(1, 4)):
            options = [(rng.choice((0, 0, 1, 2, 4)), 0)]
            for j in range(5):
                u = 1 << j
                value = potential[selected ^ u] - potential[selected]
                if value >= 8:
                    options.append((2 if value >= 16 else 1, u))
            best = max(v for v, u in options)
            move = rng.choice([u for v, u in options if v == best])
            steps.append((time, best, selected.bit_count(), move, selected & move))
            selected ^= move
        n = selected.bit_count()
        actual = gain[selected] - sum(costs[i] for i in range(5) if selected >> i & 1)
        low = max((i for i, row in enumerate(steps) if row[1] < 1), default=-1)
        high = max((i for i, row in enumerate(steps) if row[1] < 2), default=-1)
        changes = time - steps[low][0] if low >= 0 else time + 1
        at_high = steps[high][2] if high >= 0 else 0
        count = sum(1 for row in steps[high + 1 :] if row[1] == 2 and row[3])
        # Test with S per external change instead of the allowed 3*S.
        assert actual >= 24 * n + 8 * count - S * changes
        assert at_high <= n + count + changes
        stats["prefixes"] += 1
        stats["needs boundary credit"] += int(at_high > n + count)
        stats["zero delay"] += int(changes == 0)


if __name__ == "__main__":
    for _ in range(600):
        simulate()
    print(stats)
    assert stats["needs boundary credit"] > 0 and stats["zero delay"] > 0
