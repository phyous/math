# /// script
# requires-python = ">=3.12"
# dependencies = ["sympy==1.14.0", "python-flint==0.9.0"]
# ///
"""Rational primal and dual proofs on every stress interval in paper.md."""

from itertools import combinations_with_replacement, permutations, product
from math import isqrt, prod

from flint import fmpq as Q
from flint import fmpq_mat as MatrixQ
from sympy import Matrix, ones, zeros


def unit_sign(x):
    return max(x, tuple(-t for t in x))


def build(n):
    r = isqrt(n)
    xyz = [
        t
        for t in product(range(-r, r + 1), repeat=3)
        if sum(a * a for a in t) == n and t == unit_sign(t)
    ]
    m = len(xyz)
    if m == 0:
        return
    index = {t: i for i, t in enumerate(xyz)}
    actions = sorted(
        {
            tuple(index[unit_sign(tuple(s[j] * t[a[j]] for j in range(3)))] for t in xyz)
            for a in permutations(range(3))
            for s in product((-1, 1), repeat=3)
        }
    )
    edges = {}
    k = 0
    for i in range(m):
        for j in range(i, m):
            if (i, j) in edges:
                continue
            for g in actions:
                edges[g[i], g[j]] = edges[g[j], g[i]] = k
            k += 1

    def terms(d):
        return Matrix(
            [
                [prod(x[j] for j in js) for js in combinations_with_replacement(range(3), d)]
                for x in xyz
            ]
        ) / n ** (d // 2)

    u, v = terms(2), terms(4)
    basis = u[:, list(u.rref()[1])]
    H = u.row_join(v)
    mean = ones(1, m) * H / m
    res = v - basis * (basis.T * basis).inv() * (basis.T * v)
    if res.is_zero_matrix:
        return
    rows = [i for i in range(m) if all(g[i] >= i for g in actions)]
    A = zeros(21 * len(rows), k + 1)
    b = zeros(A.rows, 1)
    for z, i in enumerate(rows):
        ii = slice(21 * z, 21 * z + 21)
        b[ii, 0] = mean.T
        for j in range(m):
            A[ii, edges[i, j]] += H[j, :].T
        A[21 * z + 6 : 21 * z + 21, k] = -res[i, :].T
    return A, b, H, res, edges, xyz


def to_q(A):
    return MatrixQ(A.rows, A.cols, [Q(int(x.p), int(x.q)) for x in A])


def solve(n, log=False):
    data = build(n)
    if data is None:
        return
    A, b, H, res, edges, xyz = data
    k, m = A.cols - 1, len(xyz)
    E = zeros(k + 1, 1)
    for i in range(m):
        E[edges[i, i]] = 1
    b = b.row_join(A * E)
    rows = list(A.T.rref()[1])
    U = A[rows, :]
    perm = [k] + list(range(k))
    basis = [perm[i] for i in U[:, perm].rref()[1]]
    T = to_q(U[:, basis]).inv()
    V = to_q(U)
    w = to_q(b[rows, :])
    # Maintain B^{-1} as pivoted rows of an identity matrix.
    r = len(rows)
    I, J = range(r), range(k + 1)

    def pivot(i, j):
        nonlocal T
        M = MatrixQ(r, r)
        for a in I:
            M[a, a] = 1
            M[a, i] = (1 if a == i else -C[a, j]) / C[i, j]
        T = M * T
        basis[i] = j

    # Start from the uniform feasible point. Remove nonbasic mass.
    x = [Q(1, m)] * k + [Q(0)]
    while True:
        j = next((j for j in J if j not in basis and x[j]), None)
        if j is None:
            break
        C = T * V
        t, i = min(
            [(x[j], r)]
            + [(x[basis[i]] / (-C[i, j]), i) for i in I if basis[i] != k and C[i, j] < 0]
        )
        x[j] -= t
        for a in I:
            x[basis[a]] += t * C[a, j]
        if i != r and x[j]:
            pivot(i, j)

    full = to_q(A)
    targets = to_q(b)

    # Check all rows of the original problem, without symmetry reduction.
    obs = to_q(H)
    mean = to_q(ones(m, m) * H / m)
    residual = to_q(zeros(m, 6).row_join(res))

    def verify(z):
        rhs = T * w * MatrixQ([[1], [z]])
        X = MatrixQ(k + 1, 1)
        for i, j in enumerate(basis):
            X[j, 0] = rhs[i, 0]
        assert all(X[j, 0] >= 0 for j in range(k))
        assert full * X == targets * MatrixQ([[1], [z]])
        Xfull = MatrixQ(m, m, [X[edges[i, j], 0] for i, j in product(range(m), repeat=2)])
        assert Xfull == Xfull.transpose()
        assert Xfull * obs == mean + z * obs + X[k, 0] * residual
        return 1 - X[k, 0]

    def frontier(eta):
        nonlocal T
        z = Q(0)
        points = []
        used = set()
        while True:
            nonlocal C
            idx = tuple(sorted(basis))
            assert idx not in used
            used.add(idx)
            C = T * V
            bmat = T * w
            L = basis.index(k)
            slack = [eta * (int(j == k) - C[L, j]) for j in J]
            assert all(bmat[i, 0] + z * bmat[i, 1] >= 0 for i in I if i != L)
            if min(slack) < 0:
                assert z == 0 and not points
                j = next(j for j in J if slack[j] < 0)
                _, _, i = min(
                    (bmat[a, 0] / C[a, j], basis[a], a) for a in I if a != L and C[a, j] > 0
                )
                pivot(i, j)
                continue
            # Dual certificate. Entries cover even redundant original rows.
            y = MatrixQ(1, A.rows)
            for a, row in enumerate(rows):
                y[0, row] = eta * T[L, a]
            yy = y * full
            assert all(yy[0, j] <= 0 for j in range(k)) and yy[0, k] == eta
            assert y * targets == MatrixQ([[eta * bmat[L, 0], eta * bmat[L, 1]]])
            stop = [
                (bmat[a, 0] / (-bmat[a, 1]), basis[a], a) for a in I if a != L and bmat[a, 1] < 0
            ]
            if not stop:
                assert bmat[L, 1] == 0
                val = verify(z)
                assert not points or val == points[-1][1] + (z - points[-1][0]) * points[-1][2]
                points.append((z, val, Q(0)))
                break
            u, _, i = min(stop)
            assert u >= z
            if u > z:
                val = verify(z)
                right = verify(u)
                assert right == val - (u - z) * bmat[L, 1]
                if points:
                    a, p, s = points[-1]
                    assert p + (z - a) * s == val
                if not points or points[-1][2] != -bmat[L, 1]:
                    points.append((z, val, -bmat[L, 1]))
                z = u
            _, j = min((slack[j] / (-C[i, j]), j) for j in J if C[i, j] < 0)
            pivot(i, j)
        if len(points) > 1 and points[-2][2] == 0:
            points.pop()
        if log:
            print(eta, *[(str(z), str(v), str(s)) for z, v, s in points])
        return points

    # Begin the second side at z=0 from the initial basic feasible solution.
    init, start = basis[:], T
    hi = frontier(1)
    basis[:], T = init, start
    lo = frontier(-1)
    print(
        n,
        m,
        len(hi),
        len(lo),
        *(f"{float(a):.7f}" for a in [lo[0][1], hi[0][1], hi[-1][0] / (1 + hi[-1][0]), hi[-1][1]]),
        flush=True,
    )
    return hi, lo


if __name__ == "__main__":
    print("n pairs upperPieces lowerPieces minV maxV_at_tau0 saturation_tau saturation_V")
    records = {i: s for i in range(1, 101) if (s := solve(i))}
    print(len(records), sum(len(h) for h, _ in records.values()))
    print("Smallest, n=37", records[37][1][0])
    print("n=10", records[10][1][0])
    print("n=14", records[14][0])
    print("n=13", records[13][0])
    print("n=6", records[6][0])
    assert all(len(lo) == 1 for hi, lo in records.values())
    assert len(records) == 75 and sum(len(h) for h, _ in records.values()) == 2022
    assert len(records[89][0]) == max(len(h) for h, _ in records.values()) == 236
    assert len(records[41][0]) == 74
    assert records[6][0] == [(0, Q(7, 6), 2), (Q(7, 24), Q(7, 4), 0)]
    assert records[13][0] == [(0, Q(563, 441), Q(244, 147)), (Q(61, 75), Q(197, 75), 0)]
    assert records[37][1][0][1] == Q(1369, 3891)
    assert records[10][1][0][1] == records[40][1][0][1] == Q(50, 123)
    assert [i for i, (hi, lo) in records.items() if lo[0][1] < Q(5, 12)] == [10, 37, 40]
    # Between affine breakpoints U is concave in z, hence the maximum
    # excess above U occurs at a breakpoint. On the last ray U increases.
    excess = {
        i: max(v - (25 + 60 * z) / (18 * (1 + z)) for z, v, _ in hi)
        for i, (hi, lo) in records.items()
    }
    bad = {i: g for i, g in excess.items() if g > 0}
    print("upper exceptions", bad)
    assert bad == {13: Q(7459, 20400), 52: Q(7459, 20400)}
    assert records[52][0] == records[13][0]
