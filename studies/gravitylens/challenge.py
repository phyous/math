# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Independent direct symbolic differentiation at the dominant-mass example."""

import sympy as s

z, w, h = s.symbols("z w h", real=True)
p = s.Matrix([1, 0, z])
u = s.Matrix([1, h])


def jac(x, y):
    a, b = x[:2, 0], y[:2, 0]
    A, B = x.dot(x), y.dot(y)
    d = (x - y).dot(x - y)
    F = (A / d) ** s.Rational(3, 2)
    force = F * (A * b - B * a)
    return force, F


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def test(x, y, j):
    state = {z: 1, w: j}
    q = s.Matrix([x, y, w])
    g, F = jac(p, q)
    A = g.diff(z).subs(state) / F.subs(state)
    B = g.diff(w).subs(state) / F.subs(state)
    assert det(A, B) != 0
    k, H = jac(q, p)
    E = k.diff(z).subs(state) / H.subs(state)
    F = k.diff(w).subs(state) / H.subs(state)
    assert det(E, F) != 0
    vals = []
    for a, b, m in [(z, z, 1), (z, w, 2), (w, w, 1)]:
        vec = m * k.diff(a, b).subs(state) / H.subs(state)
        vals.append(s.factor(det(vec, F) / det(E, F)))
    a, b, c = vals
    print((x, y, j), tuple(A), tuple(B), det(A, B), det(E, F), vals, a - b**2 / (4 * c))
    n = -det(A, u)
    r = det(B, u)
    return s.expand(a * r * r + b * n * r + c * n * n), r


G, H, J = [test(*x) for x in [(0, 1, 2), (1, 1, 1), (2, 1, -1)]]
P = s.Poly(G[0] * H[1] ** 2 - H[0] * G[1] ** 2, h)
Q = s.Poly(G[0] * J[1] ** 2 - J[0] * G[1] ** 2, h)
print(P, Q)
assert s.gcd(P, Q).degree() == 0 and P.degree() == Q.degree() == 4
print(s.resultant(P, Q))
assert s.resultant(P, Q) == -s.Rational(35107686261593634949446656, 119574225)
