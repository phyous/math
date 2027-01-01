"""Exact tests of the linearized vacuum constraints on a Kasner three-torus.

Use even cosine modes of physical frequency m in one direction at t = 1.
The comoving torus has side 2*pi*L for an integer L chosen sufficiently
large, so all the indicated modes occur. No simulation of Einstein evolution.
"""

from fractions import Fraction as F
from itertools import product


def rank(a):
    a = [[F(x) for x in row] for row in a]
    used = 0
    for j in range(len(a[0])):
        i = next((i for i in range(used, len(a)) if a[i][j]), None)
        if i is None:
            continue
        a[i], a[used] = a[used], a[i]
        col = a[used][j]
        a[used] = [x / col for x in a[used]]
        for i in range(used + 1, len(a)):
            t = a[i][j]
            a[i] = [x - t * y for x, y in zip(a[i], a[used])]
        used += 1
    return used


def adjoint_rows(p, m):
    # The six entries of sym(m tensor v) + 2 w k = 0.
    # v is an odd sine mode, w an even cosine. At m = 0 no v survives.
    for i in range(3):
        for j in range(i, 3):
            v = [m[i] * (j == l) + m[j] * (i == l) for l in range(3)]
            yield [4 * p[i] * (i == j)] + (v if any(m) else [])


def constraints(p, m, h, v):
    # h and v are diagonal coefficients of metric and covariant k variations.
    # Scalar output is a cosine, vector output has the common -sin removed.
    tr = sum(v) - sum(a * x for a, x in zip(p, h))
    norm = 2 * sum(a * y - a * a * x for a, x, y in zip(p, h, v))
    scalar = sum(a * a * (sum(h) - x) for a, x in zip(m, h)) + 2 * sum(p) * tr - norm

    def dg(l, i, j):
        return (
            m[i] * (j == l) * h[j] + m[j] * (i == l) * h[i] - m[l] * (i == j) * h[i]
        ) / 2

    vector = []
    for i in range(3):
        div = m[i] * v[i] - sum(
            p[i] * dg(i, j, j) + p[j] * dg(j, j, i) for j in range(3)
        )
        vector.append(div - m[i] * tr)
    return [scalar, *vector]


def corrected(p, r, phase):
    # A transverse trace-free trial direction. Add f*I to the metric
    # and w*diag(4,-2,-2)/3 to k. A constant time phase is arbitrary.
    a, b, c = p
    e = b - c
    velocity = F(phase * r, 2)
    factor = (3 * a - 1) / 2
    f = (2 * e * (velocity + a) - factor * e) / (2 * r * r + factor * (1 + a))
    w = -F(3, 8) * ((1 + a) * f + e)
    h = [f, 1 + f, -1 + f]
    v = [4 * w / 3, velocity - 2 * w / 3, -velocity - 2 * w / 3]
    assert abs(f) * r < 2 and abs(w) < 2
    assert h[1] - h[2] == 2 and v[1] - v[2] == 2 * velocity
    return h, v


def main():
    modes = tests = 0
    for u in (2, 3, 5, 9, 21, 100):
        q = u * u + u + 1
        p = (F(q - 1, q), F(u + 1, q), F(-u, q))
        assert sum(p) == sum(t * t for t in p) == 1
        for m in product(range(-2, 3), repeat=3):
            assert rank(adjoint_rows(p, m)) == (4 if any(m) else 1)
            modes += 1
        for r, phase in product((4, 7, 13, 64, 1000, 10**8), (-1, 0, 1)):
            h, v = corrected(p, r, phase)
            m = [F(r), F(0), F(0)]
            assert not any(constraints(p, m, h, v))
            assert any(constraints(p, m, [F(0), F(1), F(-1)], v))
            tests += 1
    print(modes, "adjoint mode ranks and", tests, "exact corrections passed")


if __name__ == "__main__":
    main()
