"""Exact marginal peeling with an independent reconstruction check.

Rows at node v are indexed by (output label, child labels, local action).
A label may include the accumulated cost. There are no choices above the root.
"""
from collections import Counter
from fractions import Fraction as F
from random import Random


def recover(tree, masses):
    """Return a sparse list of complete labelings and their rational weights."""
    work = [Counter(m) for m in masses]
    expected = F(1)
    out = []
    while expected:
        assert all(sum(m.values()) == expected for m in work)
        chosen = {}

        def descend(v, want):
            available = [k for k, p in work[v].items() if p and (want is None or k[0] == want)]
            assert available, "child marginal is inconsistent"
            key = chosen[v] = min(available)
            assert len(tree[v]) == len(key[1])
            for w, label in zip(tree[v], key[1]):
                descend(w, label)

        descend(0, None)
        assert len(chosen) == len(tree)
        eps = min(work[v][k] for v, k in chosen.items())
        assert 0 < eps <= expected
        expected -= eps
        for v, key in chosen.items():
            work[v][key] -= eps
        out.append((eps, tuple(chosen[v] for v in range(len(tree)))))
    assert all(not any(m.values()) for m in work)
    return out


def marginals(n, mix):
    weights = [Counter() for _ in range(n)]
    for mass, rows in mix:
        for v, t in enumerate(rows):
            weights[v][t] += mass
    return weights


def trial(rng, n):
    tree = [[k for k in [2 * v + 1, 2 * v + 2] if k < n] for v in range(n)]
    # Child labels on different edges can be correlated. Entries include actual
    # cost totals to catch splicing across otherwise compatible transitions.
    def generate():
        row = [None] * n
        for v in reversed(range(n)):
            kids = tuple(row[k][0] for k in tree[v])
            action = rng.randrange(4)
            subtotal = action + sum(c for _, c in kids)
            state = (action + sum(x for x, _ in kids)) % 3
            row[v] = ((state, subtotal), kids, action)
        return tuple(row)

    a = [rng.randrange(1, 10**23) for _ in range(17)]
    original = [(F(x, sum(a)), generate()) for x in a]
    m = marginals(n, original)
    got = recover(tree, m)
    assert m == marginals(n, got)
    assert len(got) <= sum(map(len, m)) - n + 1
    assert sum(p for p, _ in got) == 1
    for p, rows in got:
        assert p > 0
        for i, (output, inputs, action) in enumerate(rows):
            assert inputs == tuple(rows[j][0] for j in tree[i])
            assert output[1] == action + sum(c for _, c in inputs)
        assert sum(row[2] for row in rows) == rows[0][0][1]
    return len(got), sum(rows not in {r for _, r in original} for _, rows in got)


def recombine():
    # Two pieces. The first can be a path 0-1 or 0-2-1. The second
    # can be 1-3-0 or 1-4-0. Cut labels fix the odd ends and selections.
    # Shelves 0 and 1 occur on both pieces but 1 has just one charge.
    paths = [[(0, 1), (0, 2, 1)], [(1, 3, 0), (1, 4, 0)]]
    stock = [(0, 0), (13, 17), (5, 0), (0, 11), (0, 23)]
    owners = [{1, 2}, {3, 4}]
    tests = 0
    for a in range(8):
        for b in range(8):
            mixes = [[F(7 - i, 7), F(i, 7)] for i in (a, b)]
            base = [next(j for j, x in enumerate(row) if x) for row in mixes]
            graph = Counter()
            expected = [F(0), F(0)]
            alternatives = []
            for i, row in enumerate(mixes):
                for j, prob in enumerate(row):
                    if not prob:
                        continue
                    path = paths[i][j]
                    for h in range(2):
                        expected[h] += prob * sum(stock[v][h] for v in owners[i] if v in path)
                    extra = j != base[i]
                    if extra:
                        alternatives.append((*path, *paths[1 - i][base[1 - i]]))
                    for x, y in zip(path, path[1:]):
                        graph[tuple(sorted((x, y)))] += 2 if extra else 1
            assert len(alternatives) <= 2
            support = set().union(*map(set, graph))
            assert all(set(path) <= support for path in alternatives)
            for v in support:
                assert sum(count for edge, count in graph.items() if v in edge) % 2 == 0
            reached = {0}
            for _ in support:
                for edge in graph:
                    if reached.intersection(edge):
                        reached.update(edge)
            assert reached == support
            for h in range(2):
                assert sum(stock[v][h] for v in reached) >= expected[h]
            tests += 1
    # Counting shelf 1 in both pieces would exceed the whole supply.
    assert 2 * stock[1][0] > sum(y[0] for y in stock)
    return tests


if __name__ == "__main__":
    rng = Random(6735)
    results = [trial(rng, n) for n in (1, 2, 3, 6, 11, 20, 31) for _ in range(18)]
    total, fresh = map(sum, zip(*results))
    assert fresh > 0
    print(len(results), "trees,", total, "recovered terms,", fresh, "new recombinations.")
    print(recombine(), "two-piece mixtures with a shared shelf and unique charges.")
    # Unequal edge marginals should fail, despite unit totals.
    try:
        recover([[1], []], [{(0, (0,), 0): F(1)}, {(1, (), 1): F(1)}])
    except AssertionError as error:
        assert "inconsistent" in str(error)
    else:
        raise AssertionError("invalid marginal accepted")
