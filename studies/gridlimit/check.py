"""Specialize the actual cycle log differentials, without matroid union.

For a plane graph with independent indeterminates or a common line w=z,
each nonzero minor here proves nonvanishing in characteristic zero via
the free radical algebra (Lemma 3). A zero never certifies dependence.
"""

from itertools import combinations
from random import Random

P = 2147483647
assert P % 4 == 3 and all(P % i for i in range(2, 46341))


def add(a, b, coef=1):
    return [(x + coef * y) % P for x, y in zip(a, b, strict=True)]


def extend(basis, row):
    for k in sorted(basis):
        if row[k]:
            row = add(row, basis[k], -row[k])
    for k, x in enumerate(row):
        if x:
            inv = pow(x, -1, P)
            basis[k] = [(v * inv) % P for v in row]
            return 1
    return 0


def specialize(n, m, line, seed):
    # Sample smaller side first. Require BOTH nonzero roots in F_p
    # with d distinct from 0 and 4 on every possible pair.
    rng = Random(seed)

    def point():
        x = rng.randrange(1, P)
        return (x, x if line else rng.randrange(1, P))

    left = [point() for _ in range(n)]
    right = []
    jac = {}
    for _ in range(100000):
        j = len(right)
        if j == m:
            return jac
        a, b = point()
        if (a, b) in right:
            continue
        for i, (z, w) in enumerate(left):
            d = (z - a) * (w - b) % P
            D = d * (d - 4) % P
            s = pow(D, (P + 1) // 4, P)
            if not s or s * s % P != D:
                break
            if rng.randrange(2):
                s = -s
            lam = (2 - d - s) * pow(2, -1, P) % P
            assert lam and (2 - lam - pow(lam, -1, P)) % P == d, "distance relation"
            assert (pow(lam, -1, P) - lam - s) % P == 0, (
                "label logarithmic derivative sign"
            )
            row = [0] * (2 * (n + m))
            row[2 * i : 2 * i + 2] = [w - b, z - a]
            row[2 * (n + j) : 2 * (n + j) + 2] = [b - w, a - z]
            if line:
                row = [x + y for x, y in zip(row[::2], row[1::2], strict=True)]
            jac[i, n + j] = [t * pow(s, -1, P) % P for t in row]
            assert all(
                (s * x - y) % P == 0 for x, y in zip(jac[i, n + j], row, strict=True)
            ), "distance differential recovery"
        else:
            right.append((a, b))
    raise AssertionError("specialization search failed")


def cycle_basis(graph, rows):
    # Assign potentials along a spanning tree. Each chord gives one
    # fundamental cycle. The inputs here are connected.
    potentials = {0: [0] * len(rows[graph[0]])}
    pending = list(graph)
    while pending:
        take = next(
            k for k, (i, j) in enumerate(pending) if i in potentials or j in potentials
        )
        i, j = pending.pop(take)
        r = rows[i, j]
        if j not in potentials:
            potentials[j] = add(potentials[i], r)
        elif i not in potentials:
            potentials[i] = add(potentials[j], r, -1)
        else:
            yield add(add(potentials[i], r), potentials[j], -1)


def test(rows, n, m, omitted, free, relative, line=False):
    graph = sorted(set(rows) - set(omitted))
    assert len(graph) == n * m - len(omitted), "shape count"
    cycles = list(cycle_basis(graph, rows))
    assert len(cycles) == len(graph) - n - m + 1, "cycle space dimension"
    # A pure vertex potential must vanish under the same cycle map.
    potential = {(i, j): [j * j - i * i] for i, j in graph}
    assert all(c == [0] for c in cycle_basis(graph, potential)), (
        "cycle failed to kill a gradient"
    )
    span = {}
    for c in cycles:
        extend(span, c)
    one = sum(extend(span.copy(), rows[e]) for e in graph)
    assert one == (len(graph) if free else 0), "individual relative transcendence"
    if free:
        assert len(span) == len(cycles), "cycle minor must be full"
    growth = sum(extend(span, rows[e]) for e in graph)
    assert growth == relative, "total relative rank"
    rigid = (n + m - 1) if line else min(len(graph), 2 * (n + m) - 3)
    assert len(span) == rigid, "specialized distance rank"
    return len(graph)


def main():
    count = labels = 0
    # These five contain every complete shape of area below 30, allowing transpose.
    for seed in [19, 103]:
        for n, m in [(1, 29), (2, 14), (3, 9), (4, 7), (5, 5)]:
            jac = specialize(n, m, False, seed)
            r = min(n * m, 2 * (n + m) - 3)
            labels += test(jac, n, m, (), True, r - (n - 1) * (m - 1))
            count += 1
        for n, m in [(3, 4), (4, 8), (5, 6)]:
            line = n == 3
            jac = specialize(n, m, line, seed)
            excess = 1 if (n, m) == (5, 6) else 0
            for k in range(excess + 2):
                for holes in combinations(jac, k):
                    labels += test(
                        jac, n, m, holes, k > excess, max(0, k - excess), line
                    )
                    count += 1
    print(count, "graphs with root choices,", labels, "label checks")


if __name__ == "__main__":
    main()
