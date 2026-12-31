"""Alternate scalar Bloch-vector evaluation via spectral projections."""

from decimal import Decimal as D, getcontext

getcontext().prec = 360


def dot(v, w):
    return sum(x * y for x, y in zip(v, w))


def mult(k, v):
    return tuple(k * x for x in v)


def sub(v, w):
    return tuple(x - y for x, y in zip(v, w))


def eig(x):
    r = dot(x, x).sqrt()
    lp = ((1 + r) / 2).ln()
    lm = ((1 - r) / 2).ln()
    return (lp + lm) / 2, mult((lp - lm) / (2 * r), x) if r else x


def score(x, y, t):
    l, v = eig(x)
    k, w = eig(y)
    q = mult(t, sub(v, w))
    z = dot(q, q).sqrt()
    e = dot(x, q) / z if z else 0
    F = (1 + e) * z.exp() / 2 + (1 - e) * (-z).exp() / 2
    k = t * (l - k) + F.ln()
    return k if t == -1 else k / t


def inputs(m, u):
    return (0, 0, 1 - 2 * m), mult(1 - 2 * m, (2 * u * (1 - u * u).sqrt(), 0, 1 - 2 * u * u))


def channel(v, d, c, z):
    # Coordinates x,y,z on Pauli axes, offdiagonal=(x-iy)/2.
    x, y, h = v
    return (
        c[0] * x + c[1] * y + z[0] * (1 - h),
        c[0] * y - c[1] * x - z[1] * (1 - h),
        1 - d * (1 - h),
    )


def check(m, u, k):
    A, B = inputs(m, u)
    C = (k * B[0], k * B[1], B[2])
    return score(A, B, D(-1)), score(A, C, D(-1)), score(B, A, D(".2")), score(C, A, D(".2"))


for j, row in [
    (4, (0.4456, 0.2194, 0.2708, 0.1482)),
    (5, (0.6822, 0.7979, 0.3764, 0.2764)),
    (6, (0.9401, 2.0917, 0.4960, 0.4718)),
    (7, (1.2107, 3.8521, 0.6289, 0.7641)),
    (9, (1.7709, 7.7777, 0.9321, 1.7984)),
]:
    V = check(D(10) ** (-j), D(1) / 8, D("-.4"))
    assert tuple(round(float(q), 4) for q in V) == row
W = check(D(1) / (2**48 + 1), D(1) / 8, D("-.4"))
print("certificate", *[f"{z:.11f}" for z in W])
Z = check(D(".001"), D(1) / 3, D("-.96"))
print("moderate", *[f"{z:.11f}" for z in Z])
for d, c, z in [
    (D(".5"), (0, D(".5")), (0, D("-.25"))),
    (D(".5"), (0, 0), (D(".3"), D(".4"))),
    (D(".5"), (0, D(".5").sqrt()), (0, 0)),
    (D(".5"), (0, 0), (0, 0)),
]:
    assert dot(z, z) <= (1 - d) * (d - dot(c, c)) + D("1e-320")
    print("type", float(d), tuple(map(float, c)), tuple(map(float, z)))
    for j in (20, 100, 300):
        m = D(10) ** (-j)
        L = ((1 - m) / m).ln()
        A, B = inputs(m, 1 / (L * L + 1).sqrt())
        X = channel(A, d, c, z)
        Y = channel(B, d, c, z)
        q = score(X, Y, D(-1)) - score(A, B, D(-1))
        r = score(Y, X, D(".2")) - score(B, A, D(".2"))
        print(j, f"{q / L:.6f}", f"{r / L:.6f}")
        assert q <= L and r <= L
        if c == (0, 0) and z == (0, 0):
            assert q < 0
        elif j >= 100:
            assert q > L / 2
        if j >= 100:
            assert r > L / 3
