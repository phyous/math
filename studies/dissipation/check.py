"""Exact flux checks and independent path elimination. Standard library only."""

from fractions import Fraction as F
from math import fsum, log
from random import Random


def solve(a, b):
    rows = [row + [v] for row, v in zip(a, b)]
    for i in range(len(rows)):
        pivot = rows[i][i]
        assert pivot
        rows[i] = [v / pivot for v in rows[i]]
        for j, r in enumerate(rows):
            if i != j:
                rows[j] = [x - r[i] * y for x, y in zip(r, rows[i])]
    return [r[-1] for r in rows]


def energy(weights, rev):
    return fsum(float(x) * log(float(x / y)) for x, y in zip(weights, rev) if x)


def eliminate(d, h, states):
    """Keep path mass and its path-resolved logarithmic sum as vertices vanish."""
    n = len(d)
    w = [row[:] for row in h]
    a = [
        [float(x) * log(float(x / h[j][i])) if x else 0.0 for j, x in enumerate(r)]
        for i, r in enumerate(h)
    ]
    stay = set(range(n))
    for k in sorted(stay - states, reverse=True):
        stay.remove(k)
        c = d[k] - w[k][k]
        assert c > 0
        for i in stay:
            for j in stay:
                flow = w[i][k] * w[k][j] / c
                # All possible repetitions of loops at k are summed as
                # a geometric series, keeping the log score additive.
                a[i][j] += (
                    float(w[k][j] / c) * a[i][k]
                    + float(w[i][k] / c) * a[k][j]
                    + float(flow / c) * a[k][k]
                )
                w[i][j] += flow
    path = fsum(a[i][j] for i in states for j in states)
    pair = energy(
        [w[i][j] for i in states for j in states], [w[j][i] for i in states for j in states]
    )
    return path, pair


def test(f, states, visible):
    n = len(f)
    d = list(map(sum, f))
    assert d == list(map(sum, zip(*f)))
    h = [
        [F(0) if tuple(sorted((i, j))) in visible else v for j, v in enumerate(row)]
        for i, row in enumerate(f)
    ]

    def committor(h):
        matrix = [
            (
                [F(i == j) for j in range(n)]
                if i in states
                else [(d[i] if i == j else 0) - v for j, v in enumerate(row)]
            )
            for i, row in enumerate(h)
        ]
        return solve(matrix, [F(i in states) for i in range(n)])

    b = committor(h)
    a = committor(list(zip(*h)))
    assert all(0 <= v <= 1 for v in a + b)
    w = [x - y for x, y in zip(a, b)]
    edges = [(i, j) for i in range(n) for j in range(n) if h[i][j]]

    def bil(x, y):
        return sum(d[i] * x[i] * y[i] for i in range(n)) - sum(
            x[i] * h[i][j] * y[j] for i, j in edges
        )

    # Signed logarithm-free remainder, exact.
    z = sum((1 - a[i] * b[j]) * (h[i][j] - h[j][i]) for i, j in edges)
    assert z == bil(w, w) >= 0
    vis = [d[i] * 2 - sum(h[i]) - sum(row[i] for row in h) for i in range(n)]
    assert 2 * z == sum(h[i][j] * (w[i] - w[j]) ** 2 for i, j in edges) + sum(
        x * y * y for x, y in zip(vis, w)
    )
    entropy = energy([h[i][j] for i, j in edges], [h[j][i] for i, j in edges])
    score = fsum(float(a[i] * b[j] * h[i][j]) * log(float(h[i][j] / h[j][i])) for i, j in edges)
    extra = fsum(
        float(h[i][j] * (1 - a[i] * b[j]))
        * (log(float(h[i][j] / h[j][i])) - 1 + float(h[j][i] / h[i][j]))
        for i, j in edges
    )
    assert extra >= -1.0e-10
    assert abs(entropy - score - float(z) - extra) < 1.0e-9
    alt, pair = eliminate(d, h, states)
    assert abs(score - alt) < 1.0e-9
    assert pair >= -1.0e-9 and pair <= score + 1.0e-9 and score <= entropy + 1.0e-9
    return entropy, score, pair, float(z), extra


def cases():
    rng = Random(811)
    strict = 0
    for m in range(500):
        n = rng.randint(3, 9)
        f = [[F(i != j) for j in range(n)] for i in range(n)]
        for _ in range(n):
            cycle = rng.sample(range(n), rng.randint(2, n))
            count = rng.randint(1, 31)
            for i, j in zip(cycle, cycle[1:] + cycle[:1]):
                f[i][j] += count
        states = set(rng.sample(range(n), rng.randint(1, n - 1)))
        visible = {(i, j) for i in range(n) for j in range(i + 1, n) if rng.random() < 0.3}
        h, s, _, _, _ = test(f, states, visible)
        strict += int(h - s > 1.0e-7)
        if not visible:
            assert abs(h - s) < 1.0e-8
    print(f"500 balanced networks checked, {strict} strict hidden bounds")


def example():
    f = [
        list(map(F, row))
        for row in [
            [0, 4, 5, 2, 1],
            [2, 0, 4, 3, 3],
            [4, 3, 0, 4, 2],
            [2, 3, 2, 0, 5],
            [4, 2, 2, 3, 0],
        ]
    ]
    print("example flux", [[int(v) for v in r] for r in f])
    print(
        "hidden, path, endpoint, quadratic, convex",
        *(round(x, 9) for x in test(f, {0, 1}, {(2, 3)})),
    )
    for m in (10, 100, 1000):
        # State 0, visible pair 1--2, clockwise excess one.
        # S->T+ flow = (m+1)*2/(m+2), S->T- = m/(m+2).
        # T+->S and T-->S follow by direct branching.
        u = 2 * (m + 1) / (m + 2)
        v = m / (m + 2)
        mixed = 2 * (u - v) * log(u / v)
        total = log(2) + 2 * log((m + 1) / m)
        print(f"M={m}, mixed / total {mixed / total:.7f}")
        assert mixed < 2 * total and mixed / total > 2 - 7 / m


if __name__ == "__main__":
    example()
    cases()
