"""Construct covers, then run the delayed activation process on explicit trees."""

from itertools import combinations
from math import isqrt
from random import Random


def deadline(n, w):
    t = 0
    covered = 0
    while covered < n:
        covered += 2 * (t // w) + 1
        t += 1
    assert t <= isqrt(n * w - 1) + 1
    return t


def schedule(lengths, w):
    n = sum(lengths) + 1
    t = deadline(n, w)
    left = list(lengths)
    offset = []
    y = 0
    for x in lengths:
        offset.append(y)
        y += x
    out = [None] * t
    for i in range(t):
        r = (t - 1 - i) // w
        j = max(range(len(left)), key=left.__getitem__)
        if left[j] >= 2 * r + 1:
            out[i] = offset[j] + left[j] - r
            left[j] -= 2 * r + 1
            continue
        out[i] = 0
        tails = sorted(
            [(length - r, j) for j, length in enumerate(left) if length > r], reverse=True
        )
        # The hub position is forced to shift in this ordinary, equal-arm case.
        if w == 1 and r >= 2 and len(tails) == r and all(m == 2 for m, j in tails):
            _, j = tails[0]
            out[i] = offset[j] + 1
            out[-1] = offset[j] + r + 2
            for v, (_, j) in enumerate(tails[1:], i + 1):
                out[v] = offset[j] + r + 1
            return out, "shift"
        nxt = i + 1 + len(tails)
        short = False
        for v, (m, j) in enumerate(tails, i + 1):
            radius = (t - 1 - v) // w
            use = min(m, 2 * radius + 1)
            out[v] = offset[j] + r + (use + 1) // 2
            if use < m:
                assert use + 1 == m and nxt < t
                out[nxt] = offset[j] + r + m
                nxt += 1
                short = True
        return out, "extra" if short else "regular"
    raise AssertionError("No remaining slot for the hub")


def tree(lengths):
    adj = [[] for _ in range(1 + sum(lengths))]
    j = 0
    for a in lengths:
        prev = 0
        for _ in range(a):
            j += 1
            adj[j].append(prev)
            adj[prev].append(j)
            prev = j
    return adj


def simulate(adj, delays, plan):
    # Activate a proposed source if still inactive. Ignore transmissions arriving
    # after the deadline and schedule every other transmission explicitly.
    events = [[] for _ in plan]
    active = set()
    for i, p in enumerate(plan):
        if p is not None and p not in active:
            events[i].append(p)
        for x in events[i]:
            if x in active:
                continue
            active.add(x)
            at = i + delays[x]
            if at < len(plan):
                events[at].extend(adj[x])
    return len(active)


def partitions(n, cap):
    if n == 0:
        yield ()
    for x in range(min(n, cap), 0, -1):
        for rest in partitions(n - x, x):
            yield (x,) + rest


def verify():
    rng = Random(15361)
    count = extra = shift = 0
    for n in range(2, 25):
        for lengths in partitions(n - 1, n):
            adj = tree(lengths)
            for w in range(1, n + 1):
                plan, kind = schedule(lengths, w)
                assert simulate(adj, [w] * n, plan) == n
                count += 1
                extra += kind == "extra"
                shift += kind == "shift"
    print(count, "uniform runs; top-ups", extra, "hub shifts", shift)
    for k in (3, 4, 8, 29):
        a = [k + 2] * k
        plan, kind = schedule(a, 1)
        assert kind == "shift" and simulate(tree(a), [1] * (sum(a) + 1), plan) == sum(a) + 1
    for _ in range(1500):
        arms = rng.randrange(1, 26)
        lengths = [rng.randrange(1, 45) for _ in range(arms)]
        n = 1 + sum(lengths)
        w = rng.randrange(1, n + 1)
        delays = [rng.randrange(1, w + 1) for _ in range(n)]
        delays[rng.randrange(n)] = w
        plan, _ = schedule(lengths, w)
        assert simulate(tree(lengths), delays, plan) == n
    print("All 1,500 unequal-delay trials and the large shifted-hub controls passed")
    # A delay of five and ten slots give five radius-one and five singleton balls.
    adj = [{i} for i in range(20)]

    def edge(i, j):
        adj[i].add(j)
        adj[j].add(i)

    for i in range(4):
        if i:
            edge(i - 1, i)
        for j in (4 + 4 * i, 6 + 4 * i):
            edge(i, j)
            edge(j, j + 1)
    maxunion = max(len(set().union(*(adj[i] for i in c))) for c in combinations(range(20), 5))
    assert maxunion + 5 < 20
    print(
        "Yu four-hub control, 5 one-step neighborhoods plus 5 singletons cover at most",
        maxunion + 5,
    )
    for n, w in [(23, 5), (29, 6), (44, 7), (71, 12)]:
        b = deadline(n, w)
        assert simulate(tree([n - 1]), [w] * n, schedule([n - 1], w)[0]) == n
        assert sum(2 * (i // w) + 1 for i in range(b - 1)) < n
        print(f"Uniform path n={n} W={w}, exact deadline {b} vs square-root {isqrt(n * w - 1) + 1}")


if __name__ == "__main__":
    verify()
