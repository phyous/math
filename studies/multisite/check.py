"""Exact finite sections of the tracking problem, in deliberately oblique coordinates.
No external packages. These exercise algebraic implications, not a fluid simulation.
"""

from fractions import Fraction as F
from random import Random

rng = Random(691131)


def mat(n, m, fn):
    return [[F(fn(i, j)) for j in range(m)] for i in range(n)]


def eye(n):
    return mat(n, n, lambda i, j: i == j)


def noise(n, m):
    return mat(n, m, lambda i, j: rng.randint(-1, 1))


def add(a, b):
    assert len(a) == len(b)
    return [[x + y for x, y in zip(v, w, strict=True)] for v, w in zip(a, b)]


def scale(t, a):
    return [[t * x for x in v] for v in a]


def sub(a, b):
    return add(a, scale(-1, b))


def cat(a, b):
    return [x + y for x, y in zip(a, b, strict=True)]


def tr(a):
    return [list(row) for row in zip(*a, strict=True)]


def mul(a, b):
    c = tr(b)
    assert len(a[0]) == len(b)
    return [[sum(x * y for x, y in zip(v, w) if x and y) for w in c] for v in a]


def elim(a, cols):
    x = [v[:] for v in a]
    r = 0
    for j in range(cols):
        i = next((i for i in range(r, len(x)) if x[i][j]), None)
        if i is None:
            continue
        x[i], x[r] = x[r], x[i]
        d = x[r][j]
        x[r] = [v / d for v in x[r]]
        for i in range(len(x)):
            if i != r and (c := x[i][j]):
                x[i] = [v - c * w for v, w in zip(x[i], x[r])]
        r += 1
    return r, x


def rank(a):
    return elim(a, len(a[0]))[0]


def solve(a, b):
    n = len(a)
    r, x = elim(cat(a, b), n)
    assert r == n
    return [v[n:] for v in x]


def size(a):
    return max(sum(map(abs, row)) for row in a)


def run(poses, extra, invsep, horizon):
    # w at site i lists time, position, pose, then q_i extra coordinates.
    sizes = [4 + b + q for b, q in zip(poses, extra, strict=True)]
    m = len(sizes)
    n = sum(sizes)
    s = 2
    tot = n + s
    common = [sum(sizes[:i]) for i in range(m)]
    local = [
        i
        for j, start in enumerate(common)
        for i in range(start + 1, start + 4 + poses[j])
    ]
    p = 1 + len(local)
    U = mat(n, p, lambda i, j: i in common if j == 0 else i == local[j - 1])
    assert rank(U) == p
    # Nonorthogonal inserts V, readers B and basis W of ker B.
    E = scale(invsep, noise(n, s))
    V = add(eye(tot)[:n], scale(invsep, noise(n, tot)))
    V = tr(V)
    B = cat(eye(n), E)
    W = scale(-1, E) + eye(s)
    C = solve(mul(B, V), B)
    Q = sub(eye(tot), mul(V, C))
    assert mul(C, V) == eye(n) and mul(Q, Q) == Q and mul(Q, W) == W
    assert size(mul(B, W)) == 0 and size(mul(C, W)) == 0
    # Forward transfer of all columns through a finite section.
    # Preserve bounded neutral directions, Jordan shears, moving errors.
    product = eye(tot)
    blocks = []
    for k in range(horizon):
        D = mat(
            n,
            n,
            lambda i, j: (
                (2 if i in common else 1)
                if i == j
                else (1 if i + 1 == j and j not in common else 0)
            ),
        )
        T = cat(D, mat(n, s, lambda i, j: 0)) + cat(
            mat(s, n, lambda i, j: 0), scale(F(1, 8), eye(s))
        )
        T = add(T, scale(invsep / 2**k, noise(tot, tot)))
        blocks.append(T)
        product = mul(T, product)

    # w_H=0. Compare the initial graph from the full product with the
    # reverse recursion for graphs w_k=L_k y_k at each step.
    def graph(R):
        return solve([row[:n] for row in R], scale(-1, [row[n:] for row in R]))

    L = graph(product[:n])
    M = mat(n, s, lambda i, j: 0)
    for T in reversed(blocks):
        M = graph(sub(T[:n], mul(M, T[n:])))
    assert L == M
    # Convert graph to equations in ambient coordinates.
    data = sub(C, mul(L, Q[n:]))
    assert mul(data, V) == eye(n)
    assert size(mul(data, add(W, mul(V, L)))) == 0
    settings = add(mul(V, U), scale(invsep, noise(tot, p)))
    d = mul(data, settings)
    assert rank(d) == p
    assert size(sub(d, U)) < F(1, 2)
    # Eliminate free setting coordinates by actual row operations.
    for fixed in sorted({0, p // 2, p}):
        J = cat([row[fixed:] for row in d], data)
        a, R = elim(J, p - fixed)
        assert a == p - fixed
        assert rank(R[a:]) == m - 1 + sum(extra) + fixed if n > a else n == a == p
    # Coinciding site columns invalidate the correction.
    if m > 1:
        vv = tr(V)
        vv[common[1]] = vv[0]
        assert rank(mul(B, tr(vv))) < n
    return n - p, float(size(L)), float(size(sub(d, U)))


if __name__ == "__main__":
    count = 0
    for poses, extra in [
        ([0], [0]),
        ([4, 4], [0, 0]),
        ([1, 3], [2, 1]),
        ([2, 1, 0], [0, 1, 2]),
        ([0] * 4, [0] * 4),
    ]:
        for horizon in [1, 4, 8]:
            for exponent in (10, 16, 22):
                state = rng.getstate()
                rng.seed(314 * horizon + sum(poses) + 11 * len(poses))
                c, slope, error = run(poses, extra, F(1, 2**exponent), horizon)
                rng.setstate(state)
                assert c == len(poses) - 1 + sum(extra)
                assert max(slope, error) < 1000 * 2 ** (-exponent)
                count += 1
            print(
                "sites", len(poses), "extras", extra, "steps", horizon, "codimension", c
            )
    print(count, "exact oblique transfer problems verified")
