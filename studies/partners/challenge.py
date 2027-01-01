"""Check low-order regular-orbit Taylor coefficients for the Newtonian entanglement question for two through ten bodies."""

from fractions import Fraction as F


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def add(x, y):
    return [a + b for a, b in zip(x, y, strict=True)]


def scale(x, c):
    return [a * c for a in x]


def sub(x, y):
    return add(x, scale(y, -1))


def hessian(d, u, x):
    # |d|^3 times the tidal tensor and its time derivative, d=q_j-q_i.
    # Displacements x describe the variation of the relative position.
    a = dot(d, d)
    b = dot(d, u)
    t = sub(x, scale(d, F(3 * dot(d, x), a)))
    du = add(scale(d, dot(u, x)), scale(u, dot(d, x)))
    dt = add(
        scale(add(du, scale(x, b)), F(-3, a)), scale(d, F(15 * b * dot(d, x), a * a))
    )
    return t, dt


def matrix(q, p, w):
    n = len(q)

    def column(z):
        out = [
            dot(w[:3], z[6:9]) - dot(z[:3], w[6:9]),
            dot(w[3:6], z[9:]) - dot(z[3:6], w[9:]),
        ]

        def action(i, j, x):
            d = sub(q[j], q[i])
            u = sub(p[j], p[i])
            return hessian(d, u, x)

        # 8 times first-order coefficient of particle 1 (own symmetric term cancels)
        out.append(
            dot(w[:3], action(0, 1, z[3:6])[0]) - dot(z[:3], action(0, 1, w[3:6])[0])
        )
        for i in range(2, n):

            def jets(x, i=i):
                v, t = [0, 0, 0], [0, 0, 0]
                for j in (0, 1):
                    g, s = action(i, j, x[3 * j : 3 * j + 3])
                    h, _ = action(i, j, x[6 + 3 * j : 9 + 3 * j])
                    # Both target distances are the same. Their common factor is omitted.
                    v = add(v, g)
                    t = add(t, add(s, h))
                return v, t

            a, b = jets(w)
            c, d = jets(z)
            out.append(dot(a, d) - dot(c, b))
        return out

    return [
        list(v)
        for v in zip(*(column([int(j == k) for j in range(12)]) for k in range(12)))
    ]


def minor(mat):
    a = [[F(y) for y in row] for row in mat]
    piv = []
    det = 1
    for j in range(len(a[0])):
        r = len(piv)
        i = next((k for k in range(r, len(a)) if a[k][j]), None)
        if i is None:
            continue
        piv.append(j)
        if r != i:
            a[i], a[r] = a[r], a[i]
            det = -det
        t = a[r][j]
        det *= t
        for i in range(r + 1, len(a)):
            a[i] = sub(a[i], scale(a[r], a[i][j] / t))
    return piv, det


if __name__ == "__main__":
    w = [1, 2, 0, 3, -1, 1, -1, 0, 1, 0, 1, 2]
    q = [[-1, 0, 0], [1, 0, 0]] + [
        [0, y, z]
        for y, z in [
            (0, 1),
            (1, 0),
            (1, 1),
            (-1, 0),
            (0, -1),
            (2, 1),
            (1, -1),
            (-1, -1),
        ]
    ]
    p = [[0, 1, 0], [0, 0, 1]] + [
        [x, y, z]
        for x, y, z in [
            (1, 1, 1),
            (2, 1, 3),
            (0, 1, 2),
            (-1, 3, 0),
            (1, 0, 1),
            (2, -1, 1),
            (-2, 3, -1),
            (0, 1, 0),
        ]
    ]
    for n in range(2, 11):
        assert all(
            dot(sub(q[1], r), sub(q[1], r)) == dot(sub(q[0], r), sub(q[0], r))
            for r in q[2:n]
        )
        a = matrix(q[:n], p[:n], w)
        piv, d = minor(a)
        assert len(piv) == n + 1 and d != 0
        assert all(dot(row, w) == 0 for row in a)
        if n == 10:
            assert piv == list(range(11)) and d == F(-270994095, 4)
        print("N", n, "pivot columns (from 1)", [j + 1 for j in piv], "minor", d)
