"""Exact finite stress tests for the weighted regression proof."""

from fractions import Fraction as Q
from itertools import combinations, product
from itertools import combinations_with_replacement as repeat


def cover(edges):
    """Look for a distribution over pairs of anchors on the six coordinates."""
    singletons = tuple(1 << i for i in range(6) if all(e & (1 << i) == 0 for e in edges))
    slots = edges + singletons
    choices = {a | b for a, b in combinations(slots, 2)}
    maximal = tuple(a for a in choices if all(a == b or a & b != a for b in choices))

    # At budget fraction 1/3 the target is a mean residual of at most 2/3.
    for u, v, w in repeat(maximal, 3):
        if all(
            (e & ~u).bit_count() + (e & ~v).bit_count() + (e & ~w).bit_count() <= 2 for e in slots
        ):
            return 3

    # A potential trap for a three-point distribution is K(2,3) + one isolate.
    assert len(singletons) == 1 and len(edges) == 6
    mix = []
    for a, b in combinations(edges, 2):
        if not a & b:
            mix.extend((a | b,) * 2)
    mix.extend(a | singletons[0] for a in edges)
    assert len(mix) == 18
    assert all(3 * sum((e & ~x).bit_count() for x in mix) <= 2 * len(mix) for e in slots)
    return 18


def graphs():
    pairs = tuple((1 << i) | (1 << j) for i, j in combinations(range(6), 2))
    total = hard = 0
    for k in range(16):
        for graph in combinations(pairs, k):
            total += 1
            hard += cover(graph) > 3
    assert total == 32768 and hard == 60
    print(total, "labeled graphs on six vertices,", hard, "needing a different mixture")


def circuits(points):
    """Find all inclusion-minimal positive dependences by rational elimination."""
    dim = len(points[0])
    for k in range(2, dim + 2):
        for subset in combinations(range(len(points)), k):
            # Test if the negative of the last point has strictly positive
            # coordinates on the other k-1 independent points.
            rows = [
                [Q(points[i][j]) for i in subset[:-1]] + [-Q(points[subset[-1]][j])]
                for j in range(dim)
            ]
            for i in range(k - 1):
                pivot = next((j for j in range(i, dim) if rows[j][i]), None)
                if pivot is None:
                    break
                rows[i], rows[pivot] = rows[pivot], rows[i]
                rows[i] = [x / rows[i][i] for x in rows[i]]
                for j in range(dim):
                    if j != i:
                        rows[j] = [x - rows[j][i] * y for x, y in zip(rows[j], rows[i])]
            else:
                if all(row[-1] > 0 for row in rows[: k - 1]) and all(
                    row[-1] == 0 for row in rows[k - 1 :]
                ):
                    yield subset


def grid():
    # Three horizontal and three vertical triangle circuits in four dimensions.
    a = (1, 0, 0, 0), (0, 1, 0, 0), (-1, -1, 0, 0)
    b = (0, 0, 1, 0), (0, 0, 0, 1), (0, 0, -1, -1)
    c = tuple(tuple(-x - y for x, y in zip(u, v)) for u, v in zip(a, b))
    points = a + b + c
    cs = set(circuits(points))
    assert cs == {(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8)}
    # A naive one-plane rank game would need mean loss <= 1 here.
    # A uniform test circuit has mean loss 7/6 against every one-plane anchor.
    for U in cs:
        loss = sum(0 if U == T else 1 if set(U) & set(T) else 2 for T in cs)
        assert loss == 7
    # Training on a horizontal orbit and two off-row points gives a
    # full-rank stationary solution. Check its gradient and loss directly.
    fit = (0, 0, 1, -1)
    used = (0, 1, 2, 3, 7)

    def dot(v):
        return sum(x * y for x, y in zip(v, fit))

    assert all(sum((dot(points[i]) - 1) * points[i][j] for i in used) == 0 for j in range(4))
    assert all(sum(p[j] for p in points) == 0 for j in range(4))
    excess = Q(sum(dot(p) ** 2 for p in points), 9)
    assert excess == Q(4, 9)
    print("Actual five-row fit on the nine-point grid, excess", excess)
    # Four independent generators of u1 are v2,v3,w2,w3.
    # Evaluate a second five-row fit directly in the original coordinates.
    genn = (4, 5, 7, 8)
    assert all(sum(points[i][j] for i in genn) == points[0][j] for j in range(4))
    fit = (Q(5, 4), Q(-5, 8), Q(-5, 8), Q(5, 16))
    weights = {0: Q(4), **{i: Q(16, 11) for i in genn}}
    assert all(
        sum(w * (dot(points[i]) - 1) * points[i][j] for i, w in weights.items()) == 0
        for j in range(4)
    )
    excess2 = Q(sum(dot(p) ** 2 for p in points), 9)
    assert excess2 == Q(25, 64)
    print("Five-row sign construction, excess", excess2)
    # A new plane reaching into a fifth dimension forces a larger circuit.
    raised = [p + (0,) for p in points] + [(0, 0, 0, 0, 1), (-1, 0, 0, 0, -1)]
    big = [s for s in circuits(raised) if len(s) > 3]
    assert big
    print(
        len(cs), "grid circuits. A fifth-coordinate attachment forces", len(big), "larger circuits."
    )


def attachments():
    """Check sign representations and test attachments to the exceptional block."""
    a = (1, 0, 0, 0), (0, 1, 0, 0), (-1, -1, 0, 0)
    b = (0, 0, 1, 0), (0, 0, 0, 1), (0, 0, -1, -1)
    c = tuple(tuple(-x - y for x, y in zip(u, v)) for u, v in zip(a, b))
    roots = a + b + c
    base = tuple(v + (0,) for v in roots) + ((0, 0, 0, 0, 1),)
    for root in roots:
        negated = tuple(-x for x in root)
        assert any(9 in t and len(t) == 5 for t in circuits(roots + (negated,)))
    tested = 0
    for v in product((-1, 0, 1), repeat=4):
        if not any(v):
            continue
        bigger = any(len(t) > 3 for t in circuits(roots + (v,)))
        assert bigger == (v not in roots)
        assert any(len(t) > 3 for t in circuits(base + (v + (-1,),)))
        tested += 1
    assert tested == 80
    print(tested, "additions in four dimensions and attachments in five dimensions")


def cycles():
    tested = 0
    for d in range(2, 65):
        for s in range((d + 2) // 3, d // 2 + 1):
            p = Q(s, d)
            for n in range(2, d + 1):
                u = n * p
                k = int(u)
                f = u - k

                # Explicitly count coverage after rotation averaging.
                def counts(size, n=n):
                    scores = [0] * n
                    for offset in range(n):
                        for i in {(offset + j) % n for j in range(2 * size)}:
                            scores[i] += 1
                    return scores

                for a, b in zip(counts(k), counts(k + 1)):
                    assert ((1 - f) * a + f * b) / n >= p + Q(1, 3)
                tested += 1
    print(tested, "cycle and budget combinations through 64 dimensions")


def examples():
    # Two response values, 1 and 3, on the j-th coordinate row.
    # For a lone retained row the squared displacement from 2 is one.
    # With neither row the minimum-norm default is zero and costs four.
    for d in range(2, 10):
        costs = [4 * d] * (2 * d + 1)
        for counts in product(range(3), repeat=d):
            m = sum(counts)
            costs[m] = min(costs[m], sum((4, 1, 0)[x] for x in counts))
        for s in range((d + 2) // 3, d + 1):
            assert min(costs[: d + s + 1]) == d - s
    print("Support allocations checked on shifted pairs through dimension nine")


if __name__ == "__main__":
    grid()
    attachments()
    graphs()
    cycles()
    examples()
