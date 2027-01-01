"""Enumerate relation spaces over F_3 and compare all nonedge prescriptions.

The finite tests concern the kernel algebra in Theorem 3. They do not
assert bounds on probabilities or on the large-field error term.
"""

from itertools import combinations, product
from collections import Counter
from math import comb


def rank(A, p):
    pivots = {}
    for row in A:
        row = list(row)
        for i in range(len(row)):
            w = row[i] % p
            if not w:
                continue
            if i not in pivots:
                pivots[i] = [v * pow(w, -1, p) % p for v in row]
                break
            row = [(v - w * b) % p for v, b in zip(row, pivots[i])]
    return len(pivots)


def kernels(n, r, p):
    # Columns of a map with a row-reduced basis of relations.
    for pv in combinations(range(n), r):
        rest = [i for i in range(n) if i not in pv]
        cells = [(i, j) for i in pv for j, k in enumerate(rest) if i < k]
        for values in product(range(p), repeat=len(cells)):
            A = [[0] * (n - r) for _ in range(n)]
            for j, k in enumerate(rest):
                A[k][j] = 1
            for (i, j), v in zip(cells, values):
                A[i][j] = v
            yield A


def audit(edges, p=3):
    blocks = {}
    n = 0
    for e, h in edges:
        blocks[e] = set(range(n, n + h))
        n += h
    verts = sorted({i for e, h in edges for i in e})
    stars = {i: set().union(*(x for e, x in blocks.items() if i in e)) for i in verts}
    outside = [e for e in combinations(verts, 2) if e not in blocks]
    # Try every set of nonedges prescribed to have zero intersection.
    zero = product((0, 1), repeat=len(outside))
    exact = {frozenset(e for e, b in zip(outside, row) if b): Counter() for row in zero}
    for r in range(1, n):
        for A in kernels(n, r, p):

            def dim(S):
                return rank([A[u] for u in S], p)

            if any(dim(B) < len(B) for B in blocks.values()):
                continue
            a = {i: dim(S) for i, S in stars.items()}
            h = {(i, j): a[i] + a[j] - dim(stars[i] | stars[j]) for i, j in combinations(verts, 2)}
            if any(h[e] != w for e, w in edges):
                continue
            local = sum(len(B) - a[i] for i, B in stars.items())
            defect = 2 * r - local
            assert defect > 0
            # Take all two-by-two minors of the coordinate images.
            # Their row rank is the actual constrained wedge dimension.
            W = set().union(*(set(combinations(sorted(x), 2)) for x in stars.values()))
            pairs = list(combinations(range(n - r), 2))
            c = rank([[A[i][s] * A[j][t] - A[j][s] * A[i][t] for s, t in pairs] for i, j in W], p)
            delta = sum(comb(x, 2) for x in a.values()) - c - sum(comb(x, 2) for _, x in edges)
            assert defect >= 2 or (r in (1, 2) and delta == 0)
            assert not (r == 1 and not local) or delta in (0, 1, 2)
            label = r, defect, delta
            forbidden = {e for e in outside if h[e]}
            for Z in exact:
                if Z.isdisjoint(forbidden):
                    exact[Z][label] += 1
    # Compare the direct quotient calculation to edge subsets only.
    for closed in exact:
        predict = Counter()
        pairs = list(closed) + list(blocks)
        for take in range(2, len(edges) + 1):
            for sub in combinations(blocks, take):
                ways = 1
                for e in sub:
                    ways *= p ** len(blocks[e]) - 1
                ways //= p - 1
                meet = set.intersection(*map(set, sub))
                V = set.union(*map(set, sub))
                if len(V) == 3 and take == 3:
                    predict[2, 1, 0] += ways
                if any(not meet.intersection(f) and all(set(f) & set(e) for e in sub) for f in pairs):
                    continue
                if meet:
                    predict[1, 1, 0] += ways
                else:
                    delta = take // 2 - 1 if len(V) == 4 else 0
                    predict[1, 2, delta] += ways
        # Compare every one-dimensional kernel and every defect-one
        # kernel. This includes triangle identifications of rank two.
        got = {k: v for k, v in exact[closed].items() if k[0] == 1 or k[1] == 1}
        assert got == predict, (edges, closed, predict, got)
    print(n, "slots,", len(exact), "nonedge masks passed")
    return exact


if __name__ == "__main__":

    def graph(code):
        return [((int(x[0]), int(x[1])), int(x[2:]) if len(x) > 2 else 1) for x in code.split()]

    total = 0
    for s in (
        "01 12",
        "012 12 23 03",
        "01 12 23 03",
        "01 12 23 34 04",
        "01 12 02 03",
        "01 12 02 03 13 23",
        "01 23 45",
        "012 022 12",
        "01 12 23 34",
        "01 02 03 04 05",
        "01 12 23 03 02",
        "01 02 03 45",
    ):
        print(s)
        census = audit(graph(s))
        total += len(census)
        free = census[frozenset()]
        if s == "01 12 23 03":
            assert free[1, 2, 1] == 8, "cycle exceptional line count changed"
            assert all(table[1, 2, 1] == 0 for Z, table in census.items() if Z), (
                "a constrained diagonal must exclude the cycle correction"
            )
        if s == "01 12 02 03 13 23":
            assert free[1, 2, 2] == 32, "complete exceptional line count changed"
    print("Total nonedge masks", total)
