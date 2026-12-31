from itertools import product


def tests(m, a, b):
    def jump(w, k):
        cost = 0
        while w.count(1) != k:
            bit = int(w.count(1) > k)
            j = w.index(bit)
            cost += 2 * j + 1
            w = w[:j] + (1 - bit,) + w[j + 1 :]
        return cost, w

    words = list(product((0, 1), repeat=m))
    arc = {u: [jump(u, k) for k in range(m + 1)] for u in words}
    pairs = {(u, v) for u in words for v in words if sum(u) == sum(v)}
    expected = {
        (u, v)
        for u, v in pairs
        if all(
            b * max(i, j) <= a * min(i, j)
            for t in (0, 1)
            for i, j in zip(
                [2 * k + 1 for k, x in enumerate(u) if x == t],
                [2 * k + 1 for k, x in enumerate(v) if x == t],
            )
        )
    }
    while True:
        prev = pairs
        pairs = {
            (u, v)
            for u, v in prev
            if all(
                b * max(i, j) <= a * min(i, j) and (x, y) in prev
                for (i, x), (j, y) in zip(arc[u], arc[v])
            )
        }
        if prev == pairs:
            break
    assert pairs == expected
    pack = []
    for u in words:
        ch = [0] + [j for j in range(1, m) if u[j] != u[j - 1]]
        if all((2 * j + 1) * b > (2 * i + 1) * a for i, j in zip(ch, ch[1:])):
            pack.append(u)
    assert all((u, v) not in pairs for u in pack for v in pack if u != v)
    assert len(pack) == bound(m, a, b)[0]
    return len(words) ** 2


def bound(m, a, b):
    count = [1] * (m + 1)
    cost = [1] * (m + 1)
    for i in reversed(range(m)):
        g = min(m, (a * (2 * i + 1) + b) // (2 * b))
        count[i] = count[i + 1] + count[g]
        cost[i] = min((1 + j - i) * cost[j] for j in range(i + 1, g + 1))
    g = min(m, (a + b) // (2 * b))
    return 2 * count[g], cost[0]


print(
    "pairs",
    sum(
        tests(m, a, b) for m in range(1, 8) for a, b in ((101, 100), (3, 2), (2, 1), (3, 1), (4, 1))
    ),
)
for m in (255, 1023, 4095):
    print(m + 1, [(v - 1).bit_length() for b in (100, 99) for v in bound(m, 101, b)])
