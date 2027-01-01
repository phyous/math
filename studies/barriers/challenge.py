"""Independent exact profile-value and one-sided gradient tests."""

from fractions import Fraction as Q
from itertools import combinations, pairwise

N = 81


def digit(i, m):
    r = 3**i
    return ((m + (r - 1) // 2) // r + 1) % 3 - 1


breaks = [Q(1, 10), Q(1, 8), Q(9, 50)]
nodes = [(0, 0), (Q(1, 10), -Q(1, 30)), (Q(1, 8), -Q(1, 8)), (Q(9, 50), Q(9, 50))]
step = Q(1, 10**7)


def J(u):
    for (a, b), (c, d) in pairwise(nodes):
        if u <= c:
            return ((u - a) * d + (c - u) * b) / (c - a)
    return u


def T(y):
    # Rational piecewise-polynomial surrogate, exactly affine near each end.
    h = y // 1
    u = y - h
    if u <= Q(1, 4):
        val = u / 3
    elif u >= Q(3, 4):
        val = Q(2, 3) - (1 - u)
    else:
        val = u / 3 + Q(2, 3) * (u - Q(1, 4)) ** 2
    return val if h % 2 == 0 else Q(2, 3) - val


def build(t, y, orientation=1):
    h = -((-y) // 1)
    sigma = 1 if h % 2 == 0 else -1
    whole = int(t // 1)
    tau = t - whole
    lam = min(tau, 1 - tau)
    arr = []
    for i in range(6):
        power = 3**i
        u = power * (h - y) / lam if lam else Q(0)
        arr.append(power * T(y) + orientation * sigma * lam * (J(u) - u))
    return [
        tau * arr[0] + sum(digit(i, m + whole) * arr[i] for i in range(6))
        for m in range(-N // 2 + 1, N // 2 + 1)
    ]


def secant(t, y, u, v):
    # Exact derivative at this piece by degree-two one-sided stencil.
    fs = [build(t + i * step * u, y + i * step * v) for i in range(3)]
    return [(4 * b - 3 * a - c) / (2 * step) for a, b, c in zip(*fs)]


def face_gradients(t, y, dy, dt):
    # At a moving interface choose vectors with dy dominating kink speed.
    c = secant(t, y, dt, dy)
    a = secant(t, y, dt, 2 * dy)
    assert dt in (-1, 1) and dy in (-1, 1)
    return [(dy * (a0 - c0), dt * (2 * c0 - a0)) for a0, c0 in zip(a, c)]


def check_continuity(t, y, dy, dt):
    a, b, c, d = [build(t + i * step * dt, y + i * step * dy) for i in range(4)]
    assert all(z == 3 * w - 3 * v + u for z, w, v, u in zip(a, b, c, d))


def minnorm(a, b):
    if a == b:
        return max(abs(x) for x in a)
    x, y = a
    dx, dy = b[0] - x, b[1] - y
    w = [0, 1]
    for u, v in ((x, dx), (y, dy), (x - y, dx - dy), (x + y, dx + dy)):
        if v:
            q = -u / v
            if 0 < q < 1:
                w.append(q)
    return min(max(abs(x + s * dx), abs(y + s * dy)) for s in w)


def regular():
    worst = 1000
    seen = 0
    # Every mobile crease in each spatial parity, both clock directions.
    for t in (Q(1, 3), Q(2, 3)):
        for h in (0, 1):
            for r in [Q(0)] + [u / (3**i) for i in range(5) for u in breaks]:
                y = h - min(t, 1 - t) * r
                sides = []
                for dy in (-1, 1):
                    check_continuity(t, y, dy, 1)
                    sides.append(face_gradients(t, y, dy, 1))
                for i, j in combinations(range(N), 2):
                    gs = [
                        tuple(v - u for u, v in zip(side[i], side[j])) for side in sides
                    ]
                    worst = min(worst, minnorm(*gs))
                    seen += 1
    assert worst >= Q(1, 25)
    print("crease segments", seen, "minimum sup gap", worst)


def seams():
    seen = 0
    for t in (Q(0), Q(1, 2), Q(1)):
        for h in (0, 1):
            for y in [h - Q(1, 10), h - Q(1, 8), h - Q(1, 5), h - Q(9, 10)]:
                for dy in (-1, 1):
                    for dt in (-1, 1):
                        check_continuity(t, y, dy, dt)
                        side = face_gradients(t, y, dy, dt)
                        for i, j in combinations(range(N), 2):
                            assert side[j][0] - side[i][0] == (j - i) * (
                                2 * (h % 2) - 1
                            ) * (1 if y >= h - Q(1, 4) else Q(1, 3))
                            assert side[j][1] == side[i][1]
                            seen += 1
    # Wrong sign would break differentiability at the spatial kink.
    bad = Q(1, 3)
    base = build(bad, Q(0), -1)
    minus = build(bad, -step, -1)
    plus = build(bad, step, -1)
    assert any(a + c != 2 * b for a, b, c in zip(minus, base, plus))
    # A hole is still necessary at the half-turn boundary.
    t, y = Q(1, 2), -Q(1, 16)
    g = []
    for dy in (-1, 1):
        for dt in (-1, 1):
            a = face_gradients(t, y, dy, dt)
            # Compare turn 0 to turn 1.
            g.append([a[41][j] - a[40][j] for j in (0, 1)])
    assert g[0][1] == -g[1][1] and g[2][1] == -g[3][1]
    assert g[0][0] * g[2][0] < 0
    assert abs(y) < Q(109, 1000)
    print("seam checks", seen, "negative controls passed")


def stresses():
    # Large integer shifts: digit differences ±2, cancellation through arbitrarily many digits.
    worst = 1
    for j in (1, 5, 25, 100):
        q = 3**j
        for m in (q // 2, -q // 2, (3 * q) // 2, -(3 * q) // 2, -q):
            for k in (1, 2, q, q + 1):
                D = [digit(i, m + k) - digit(i, m) for i in range(j + 4)]
                assert sum(v * 3**i for i, v in enumerate(D)) == k
                for i in (0, j - 1, j, j + 1):
                    power = 3**i
                    A = sum(v * 3**l for l, v in enumerate(D) if l > i)
                    B = sum(v * 3**l for l, v in enumerate(D) if l < i)
                    for u in breaks:
                        slopes = [
                            Q(y2 - y1, x2 - x1)
                            for (x1, y1), (x2, y2) in pairwise(nodes)
                            if x1 <= u <= x2
                        ]
                        if u == breaks[-1]:
                            slopes.append(Q(1))
                        vals = [
                            (A - Q(B, 3) + power * D[i] * s, D[i] * (J(u) - u * s))
                            for s in slopes
                        ]
                        worst = min(worst, minnorm(*vals))
    assert worst >= Q(1, 25)
    print("100-digit carry stress", worst)


if __name__ == "__main__":
    regular()
    seams()
    stresses()
