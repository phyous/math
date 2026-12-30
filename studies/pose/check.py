"""Rational replay. Geometry generates raw ranges independently of the harmonic inverse."""

import random
from fractions import Fraction as Q
from itertools import combinations, product


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def conj(a):
    return (a[0], -a[1])


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def norm(a):
    return dot(a, a)


def unit(q):
    return Q(1 - q * q, 1 + q * q), Q(2 * q, 1 + q * q)


def range2(pair, pose):
    a, b = pair
    r, t = pose
    return norm(sub(add(t, mul(r, b)), a))


def solve(matrix, rhs):
    n = len(matrix)
    assert len(rhs) == n and all(len(row) == n for row in matrix)
    m = [list(map(Q, row)) + [Q(v)] for row, v in zip(matrix, rhs)]
    for j in range(n):
        r = next(k for k in range(j, n) if m[k][j])
        m[j], m[r] = m[r], m[j]
        m[j] = [x / m[j][j] for x in m[j]]
        for k in range(n):
            if k != j and m[k][j]:
                m[k] = [x - m[k][j] * y for x, y in zip(m[k], m[j])]
    return [row[-1] for row in m]


def ellipse(b):
    x, y = b
    return (2 * x, 4 * y), b


def invert(pairs, measurements):
    mat = []
    rhs = []
    for (a, b), d in zip(pairs, measurements):
        mat.append([1, *b, *mul(b, b)])
        rhs.append(d - norm(a) - norm(b))
    k, h, j, p, q = solve(mat, rhs)
    c, s = p / 2, -q / 2
    r = c, s
    if norm(r) != 1:
        return None
    t = tuple(solve([[c - 2, s], [-s, c - 4]], [h / 2, j / 2]))
    if k != norm(t) - 6 * c:
        return None
    return r, t


def replay(pairs, pose, edits):
    correct = tuple(range2(pair, pose) for pair in pairs)
    data = tuple(z + edits.get(i, 0) for i, z in enumerate(correct))
    valid = set()
    for subset in combinations(range(len(pairs)), 5):
        pred = invert([pairs[i] for i in subset], [data[i] for i in subset])
        if not set(subset) & set(edits):
            assert pred == pose
        if pred and sum(range2(pair, pred) != z for pair, z in zip(pairs, data)) <= len(edits):
            valid.add(pred)
    assert valid == {pose}


def differences(pairs, p, q):
    return sum(range2(pair, p) != range2(pair, q) for pair in pairs)


def cardinal():
    # Four readings collide with a half-turn between poses.
    pairs = [ellipse(b) for b in [(1, 0), (0, 1), (-1, 0), (0, -1)]]
    p, q = ((0, 1), (0, 0)), ((0, -1), (0, 0))
    assert differences(pairs, p, q) == 0
    extra = [ellipse(unit(Q(i))) for i in (2, 3, 4, 5)]
    data = [range2(pair, p) for pair in pairs + extra[:2]] + [range2(pair, q) for pair in extra[2:]]
    assert all(
        sum(range2(pair, r) != z for pair, z in zip(pairs + extra, data)) == 2 for r in (p, q)
    )


def full_rank_examples():
    pairs = [
        ((0, 0), (0, 0)),
        ((1, 0), (1, 0)),
        ((2, 0), (4, 0)),
        ((0, 1), (0, 1)),
        ((0, 2), (0, 4)),
        ((1, 0), (0, 1)),
    ]
    rows = [
        [1, -2 * a[0], -2 * a[1], 2 * b[0], 2 * b[1], -2 * dot(a, b), -2 * dot(a, mul((0, 1), b))]
        for a, b in pairs
    ]
    assert solve([row[:5] for row in rows[:5]], [-row[5] for row in rows[:5]]) == [0, 2, 2, 3, 3]
    u, x1, x2, y1, y2, s = solve([row[:5] + row[6:] for row in rows], [-row[5] for row in rows])
    assert s == -1 and u * (1 + s * s) - 2 * dot((x1, x2), mul((1, s), (y1, y2))) == -24


def secants():
    # Every random secant can also be realized as a first derivative, even
    # at a pose unrelated to the two initial poses.
    r = random.Random(609)

    def point():
        return (r.randrange(-7, 8), r.randrange(-7, 8))

    def rot():
        return unit(Q(r.randrange(-10, 10), r.randrange(1, 8)))

    for j in range(500):
        a, b, t, f = point(), point(), point(), point()
        h = rot()
        k = rot() if j % 5 else h
        x, z = sub(t, f), sub(h, k)
        y = sub(mul(conj(h), t), mul(conj(k), f))
        u = norm(t) - norm(f)
        assert u * norm(z) == 2 * dot(x, mul(z, y))
        d = range2((a, b), (h, t)) - range2((a, b), (k, f))
        assert d == u - 2 * dot(a, x) + 2 * dot(b, y) - 2 * dot(a, mul(z, b))
        # A scaled tangent may have irrational rotation, so check its
        # rational squared norms and product v·y without normalization.
        if norm(z):
            assert 2 * dot(mul(conj(z), x), y) == u * norm(z)
        else:
            assert norm(x) == norm(y)


if __name__ == "__main__":
    cardinal()
    full_rank_examples()
    secants()
    print(
        "Checked four-range collision, eight-range ambiguity under two errors, generic ranks and 500 secants."
    )
    vals = [Q(0)] + [a * b for a, b in product([-1, 1], [Q(1, 3), Q(5, 6), Q(7, 4), Q(17, 3)])]
    pairs = [ellipse(unit(v)) for v in vals]
    for pose in [((1, 0), (0, 0)), ((-1, 0), (4, 2)), (unit(Q(-2, 3)), (Q(-9, 7), Q(19, 4)))]:
        replay(pairs, pose, {})
    for i, j in combinations(range(len(pairs)), 2):
        replay(pairs, (unit(Q(1, 4)), (1, 5)), {i: Q(13, 9), j: Q(19, 3)})
    print(
        "Recovered three poses on all 126 subsets of five. Corrected two altered readings at all 36 pairs of positions."
    )
