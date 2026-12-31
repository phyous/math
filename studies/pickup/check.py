"""Exact determinant and forest tests for the printed voltage pencil."""

from fractions import Fraction as F
from itertools import combinations


def determinant(m):
    # Bareiss elimination, pivoting rows when needed.
    a = [list(row) for row in m]
    den = sign = 1
    for k in range(len(a) - 1):
        if not a[k][k]:
            r = next((r for r in range(k + 1, len(a)) if a[r][k]), None)
            if r is None:
                return 0
            a[k], a[r] = a[r], a[k]
            sign = -sign
        for i in range(k + 1, len(a)):
            for j in range(k + 1, len(a)):
                q, r = divmod(a[k][k] * a[i][j] - a[i][k] * a[k][j], den)
                assert r == 0
                a[i][j] = q
        den = a[k][k]
    return sign * a[-1][-1]


def ratio(a, b):
    # d/dh log det(a+h b) at zero, via determinant multilinearity.
    return F(
        sum(determinant(a[:i] + [row] + a[i + 1 :]) for i, row in enumerate(b)), determinant(a)
    )


def lap(n, E):
    a = [[0] * n for _ in range(n)]
    for i, j, w in E:
        a[i][i] += w
        a[j][j] += w
        a[i][j] -= w
        a[j][i] -= w
    return [row[:-1] for row in a[:-1]]


def counts(n, E):
    # Build all spanning trees or two-forests directly.
    total = leaves = isolated = separations = 0
    for r in (n - 1, n - 2):
        for edges in combinations(E, r):
            comp = [1 << i for i in range(n)]
            val = 1
            deg = [0] * n
            for i, j, w in edges:
                if comp[i] == comp[j]:
                    break
                val *= w
                union = comp[i] | comp[j]
                deg[i] += 1
                deg[j] += 1
                for z in range(n):
                    if (union >> z) & 1:
                        comp[z] = union
            else:
                if r == n - 1:
                    total += val
                    leaves += val * deg.count(1)
                else:
                    isolated += val * deg.count(0)
                    separations += val * sum(
                        comp[i] != comp[i - 1] == comp[(i + 1) % n] for i in range(n)
                    )
    return total, leaves, isolated, separations


def inspect(n, E, forests=True):
    C = lap(n, E)
    if not determinant(C):
        return None
    G = lap(n, [(i, (i + 1) % n, 1) for i in range(n)])
    # Use the voltage equation literally with two forward differences.
    A = [
        [int(i == j) - 2 * int((i + 1) % n == j) + int((i + 2) % n == j) for j in range(n - 1)]
        for i in range(n - 1)
    ]
    direct = ratio(C, A)
    reverse = ratio(A, C)
    passive = ratio(G, C)
    assert determinant(G) == determinant(A) == n
    assert passive == sum(F(w * abs(j - i) * (n - abs(j - i)), n) for i, j, w in E)
    assert reverse == sum(w for i, j, w in E) - passive
    degree = max(C[i][i] for i in range(n - 1))
    degree = max(degree, sum(w for i, j, w in E if n - 1 in (i, j)))
    assert direct >= F(2, degree)
    if forests:
        total, leaves, isolated, separations = counts(n, E)
        assert total == determinant(C) and F(separations, total) == direct
        assert degree * separations >= degree * isolated >= leaves >= 2 * total
    return direct, reverse, passive, determinant(C)


def run():
    num = both = tight = 0
    for n in range(3, 6):
        pairs = list(combinations(range(n), 2))
        for mask in range(1 << len(pairs)):
            for w in (0, 1):
                E = [
                    (i, j, 1 + w * ((3 * i + j) % 4))
                    for k, (i, j) in enumerate(pairs)
                    if (mask >> k) & 1
                ]
                ans = inspect(n, E)
                if ans:
                    num += 1
                    both += ans[1] < 0
                    tight += ans[0] == F(
                        2, max(sum(c for i, j, c in E if v in (i, j)) for v in range(n))
                    )
    print(
        num, "connected weighted instances,", both, "with negative reciprocal sum,", tight, "sharp."
    )
    assert num == 1540
    for n in (3, 4, 5, 6, 8, 11):
        E = [(i, (i + 1) % n, 3) for i in range(n)]
        assert inspect(n, E)[:2] == (F(1, 3), F(3))
    print("Uniform cycles attain equality and have positive reciprocal sum.")
    for r in (1, 2, 3):
        # Center plus complete hex rings, with the first ring wound in cyclic order.
        points = [(0, 0)]
        for k in range(1, r + 1):
            x, y = k, 0
            for dx, dy in [(0, -1), (-1, 0), (-1, 1), (0, 1), (1, 0), (1, -1)]:
                for _ in range(k):
                    points.append((x, y))
                    x += dx
                    y += dy
        n = len(points)
        assert len(set(points)) == n == 1 + 3 * r * (r + 1)
        E = [
            (i, j, 1)
            for i, (x, y) in enumerate(points)
            for j, (u, z) in enumerate(points[:i])
            if max(abs(x - u), abs(y - z), abs(x + y - u - z)) == 1
        ]
        assert len(E) == 3 * r * (3 * r + 1)
        direct, reverse, passive, total = inspect(n, E, forests=(r == 1))
        assert reverse < 0
        if r == 1:
            assert (reverse, passive) == (F(-12, 7), F(96, 7))
        print(
            n,
            "turns,",
            len(E),
            "contacts, direct",
            direct,
            "inverse",
            reverse,
            "passive sum",
            passive,
            "tree count",
            total,
        )


if __name__ == "__main__":
    run()
