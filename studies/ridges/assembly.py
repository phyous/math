"""Alternate finite global assembly, 100-digit Newton solves in physical x,y.
The list has two parity blocks and transverse nuisance ridges. It deliberately
checks interference from early and late splits in a single actual mixture.
Only finite numerical evidence, with underflow tails discarded."""

from decimal import Decimal as D, getcontext
from itertools import combinations

getcontext().prec = 100
nu = D(".55")
delta = D("1.415")
P = D("9.92")
r = 4
B = 16 * r * P
eps = D("1e-5")
H = 2
lam = D(2).ln() + eps


def ridges():
    out = []
    for k in range(2):
        for group, sgn in [("L", 1), ("R", -1), ("M", 0)]:
            for i in range(-2, 2) if sgn else range(-1, 1):
                c = i * P - sgn * B + k * P / 2
                depth = (int(i >= 0) * eps**3 + (i % 2) * eps**4) if sgn else D(0)
                slope = k * eps + (sgn * B if sgn else delta) * eps**2 + depth
                out.append((f"{k}{group}{i}", D(1), -slope, c, nu if not sgn else D(1), not sgn))
    for n in range(-4, 5):
        out.append((f"A{n}", D(0), D(1), n * P / 2, D(1), False))
        out.append((f"B{n}", D(-1), D(-1), (n + D(".5")) * P / 2, D(1), False))
    return out


terms = []
for name, a, b, c, v, m in ridges():
    l = lam if m else D(0)
    gamma = eps if m else (v / nu) ** 4 * eps * (-(lam**2) / (2 * eps)).exp()
    norm = 2 * v.ln() - gamma.ln() / 2 + l * l / (4 * gamma)
    assert abs(norm - (2 * nu.ln() - eps.ln() / 2 + lam**2 / (4 * eps))) < D("1e-88")
    z = (D(0), eps**H) if not name.startswith("A") else (eps**H, D(0))
    terms.append((name, a / v, b / v, c / v, v, l, gamma, *z))


def evaluate(x, y):
    gx = gy = hxx = hxy = hyy = D(0)
    for name, a, b, c, v, l, g, ax, ay in terms:
        u = a * x + b * y - c
        z = ax * x + ay * y
        h = l * z - g * z * z - u * u / 2
        if h < -800:
            continue
        f = v * h.exp()
        dx = (l - 2 * g * z) * ax - u * a
        dy = (l - 2 * g * z) * ay - u * b
        gx += dx * f
        gy += dy * f
        hxx += f * (dx**2 - a * a - 2 * g * ax * ax)
        hyy += f * (dy**2 - b * b - 2 * g * ay * ay)
        hxy += f * (dx * dy - a * b - 2 * g * ax * ay)
    return gx, gy, hxx, hxy, hyy


def critical(i, j, u, v):
    _, a, b, c, *_ = terms[i]
    _, d, e, f, *_ = terms[j]
    det = a * e - b * d
    x = ((c + u) * e - b * (f + v)) / det
    y = (a * (f + v) - (c + u) * d) / det
    for _ in range(16):
        U, V, A, B, C = evaluate(x, y)
        det = A * C - B * B
        dx = (C * U - B * V) / det
        dy = (A * V - B * U) / det
        x -= dx
        y -= dy
        if abs(dx) + abs(dy) < D("1e-44"):
            break
    assert abs(U) + abs(V) < D("1e-40") and A < 0 and det > 0, (i, j, x, y, U, V, A, det)
    return x, y


modes = []


def add(i, j, u=D(0), v=D(0)):
    x, y = critical(i, j, u, v)
    assert all(abs(x - X) + abs(y - Y) > D(".001") for X, Y in modes), (i, j, x, y)
    modes.append((x, y))


counts = [0, 0, 0, 0]
for i, j in combinations(range(20), 2):
    f, g = terms[i][0], terms[j][0]
    if f[0] != g[0]:
        add(i, j)
        counts[0] += 1
        continue
    if f[1] == g[1]:
        if f[1] != "M":
            add(i, j)
            counts[1] += 1
        continue
    n, m = int(f[2:]), int(g[2:])
    if g[1] == "M" and -2 <= 2 * m - n < 2:
        continue
    if f[1] == "L" and g[1] == "R" and n + m in (-2, 0):
        D0 = 2 * delta * (1 + D(m - n) / 128)
        for s in (D(".2"), (D0 - 1) / 2):
            add(i, j, s, s)
        add(i, j, D0 - D(".1"), D(".05"))
        add(i, j, D(".05"), D0 - D(".1"))
        counts[2] += 4
    else:
        add(i, j)
        counts[3] += 1
print("Earlier, later, matched and unmatched modes", counts, "total", len(modes))
assert len(modes) == 200
