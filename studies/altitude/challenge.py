# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0"]
# ///
"""Compute all root-avoidance probabilities in parallel on larger subgraphs."""

import numpy as np

rng = np.random.default_rng(47333)


def avoidance(n, edges):
    # Condition on current position. Each column forbids one vertex.
    free = 1 - np.eye(n)
    result = []
    for u, v in edges:
        a, b = free[u].copy(), free[v].copy()
        result.append([a, b])
        free[u] = (15 * a + b) / 16
        free[v] = (15 * b + a) / 16
        free[u, u] = free[v, v] = 0
    return np.array(result)


def audit(n, edges):
    before = avoidance(n, edges)
    after = avoidance(n, edges[::-1])[::-1]
    mark = (1 - before) * (1 - after[:, ::-1, :])
    total = mark.sum(axis=1)
    for i, (u, v) in enumerate(edges):
        total[i, u] = total[i, v] = 0
    deg = np.bincount(np.array(edges).ravel(), minlength=n)
    assert np.all(total.sum(axis=0) <= deg / 10 + 1e-11)
    moves = len(edges) / (8 * n)
    marks = total.sum() / (16 * n)
    assert moves - 2 * marks >= len(edges) / (10 * n) - 1e-11
    return marks


def run():
    cases = 0
    worst = 0
    for bits in range(3, 9):
        n = 1 << bits
        full = [(i, i ^ (1 << b)) for i in range(n) for b in range(bits) if not (i & (1 << b))]
        for mode in range(7):
            edges = full.copy()
            if mode == 1:
                edges.sort(key=lambda ab: ab[0] ^ ab[1])
            if mode >= 2:
                edges = [e for e in edges if rng.random() > (mode - 2) / 6]
                rng.shuffle(edges)
            v = audit(n, edges)
            assert abs(v - audit(n, edges[::-1])) < 1e-11
            cases += 2
            worst = max(worst, 8 * n * v / len(edges))
    print("schedules", cases, "largest observed mark-to-move ratio", worst)


if __name__ == "__main__":
    run()
