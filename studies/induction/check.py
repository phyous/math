"""Independent exact finite checks. Python 3.10+, standard library only."""

from fractions import Fraction as F
from itertools import product
from random import Random


def atan_bounds(k, n=32):
    # Alternating arctangent series at 1/k.
    assert k > 1 and n % 2 == 0
    lower = sum(F((-1) ** j, (2 * j + 1) * k ** (2 * j + 1)) for j in range(n))
    return lower, lower + F(1, (2 * n + 1) * k ** (2 * n + 1))


# (p, beta, lambda, epsilon), all decimal constants exact.
PARAMS = tuple(
    tuple(map(F, row))
    for row in [
        ("2", ".15767185", ".02486", ".10370"),
        ("3.47", ".92541494", ".07645", ".68933"),
    ]
)


def split(row):
    p, beta, lam, eps = row
    a = 1 + eps
    r = beta**2 + (beta - p * lam / 2) ** 2 / eps
    rem = (p - 1 - beta) ** 2 + (p - 1) * lam - (a - lam) / 2 - r
    assert eps > 0 and 0 < lam < a and F("-2e-8") < rem < F("-1e-8")
    return a, r, rem


def coefficient(row, pi):
    p = row[0]
    a, r, _ = split(row)
    d = p - 1
    # Maximize in the bounded dissipation coordinate y=J/H, not K/J.
    # J^3(a K+r J)^4/H^7 = y^3 (a+(r-ad)y)^4.
    y = 3 * a / (7 * (a * d - r))
    assert 0 < y < 1 / d
    ratio = y**3 * (a + (r - a * d) * y) ** 4
    # Hausdorff-Young constant to the eighth in unitary convention.
    hy8 = (2 * pi) ** (-6) * F(4, 3) ** 9 / F(4) ** 3
    # Gradient and L^2 mass one, optimal weight shift 1/3.
    g8 = hy8 * F(4, 3) ** 4 * 3 * pi**4
    assert g8 == 2**14 / (3**12 * pi**2)
    return p * g8 * (p / 2) ** 6 * ratio * (F(7, 8) ** 7 - F(7, 8) ** 8)


def bounds():
    a, b = atan_bounds(5)
    c, d = atan_bounds(239)
    lo, hi = 16 * a - 4 * d, 16 * b - 4 * c
    assert F("3.14159265358979") < lo < hi < F("3.14159265358980")
    lower, upper = 1 / coefficient(PARAMS[0], lo), 1 / coefficient(PARAMS[0], hi)
    assert F("4.42179313317") ** 8 < lower < upper < F("4.42179313318") ** 8
    p = PARAMS[1][0]
    low = coefficient(PARAMS[1], hi) / (p - 3)
    high = coefficient(PARAMS[1], lo) / (p - 3)
    assert F("0.00073197938593") < low < high < F("0.00073197938594")
    print("profile norm floor", float(lower) ** 0.125)
    print("decay coefficient", float(high))
    for row in PARAMS:
        print("sigma squared residual", float(split(row)[2]))
    print("A^(1/8),rounded sufficient diffusivity")
    for x in [5, 6, 8, 10, 12, 16, 20, 25, 32, 40, 50, 64, 80, 100]:
        target = F("0.000732") * x**8
        a, b = 0, 1000 * x * x
        while b - a > 1:
            mid = (a + b) // 2
            if F(mid, 1000) ** 7 <= target:
                a = mid
            else:
                b = mid
        assert F(a, 1000) ** 7 <= target < F(b, 1000) ** 7
        print(f"{x},{b / 1000:.3f}")


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def geometry():
    # Rational probes of the pointwise comparison BEFORE integrating
    # by parts. Direct null term uses D^2 with no frame decomposition.
    rnd = Random(271828)
    tests = 0
    for i in range(101):
        a, b, c = (rnd.randint(-30, 30) for _ in range(3))
        den = a * a + b * b + c * c
        n = [F(2 * a * c, den), F(2 * b * c, den), F(c * c - a * a - b * b, den)]
        assert dot(n, n) == 1
        m = [[F(rnd.randint(-40, 40)) for _ in range(3)] for _ in range(3)]
        m[2][2] = -m[0][0] - m[1][1]
        if i % 10 == 0:
            m = [
                [3 * x * y - (j == k) for j, x in enumerate(n)] for k, y in enumerate(n)
            ]
        g = [dot(y, n) for y in m]
        h = [dot(y, n) for y in zip(*m)]
        sigma = dot(g, n)
        j = dot(h, h)
        k = sum(dot(x, x) for x in m) - j
        trace_square = sum(dot(x, y) for x, y in zip(m, zip(*m)))
        w2 = dot(g, g) - sigma**2
        assert 0 <= w2 <= k - sigma**2 / 2 and sigma**2 <= j
        for row in PARAMS:
            p, beta, lam, eps = row
            alpha, r, rem = split(row)
            direct = [x + (p - 2) * sigma * z - beta * y for x, y, z in zip(g, h, n)]
            null = trace_square + (p - 2) * dot(g, h)
            actual = dot(direct, direct) + lam * null
            rhs = alpha * k + r * j
            assert actual <= rhs + rem * sigma**2
            d = p - 1
            x0 = (4 * d * alpha - 7 * r) / (3 * alpha)
            assert (
                j**3 * rhs**4 <= (alpha * x0 + r) ** 4 * ((k + d * j) / (d + x0)) ** 7
            )
            tests += 1
    print("oblique null and optimization tests", tests)


# Exact Gaussian integers as pairs of Python integers. Fourier synthesis
# uses exp(i k·x). Compare independent quadratic terms coefficient by
# coefficient for a divergence-free polynomial and a magnetic seed.
ZERO = ((0, 0),) * 3


def plus(x, y):
    return x[0] + y[0], x[1] + y[1]


def minus(x, y):
    return x[0] - y[0], x[1] - y[1]


def times(x, y):
    return x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0]


def imul(x):
    return -x[1], x[0]


def diff(x, y):
    return tuple(minus(a, b) for a, b in zip(x, y))


def wave_dot(k, v):
    return tuple(sum(a * b for a, b in zip(k, c)) for c in zip(*v))


def curl(k, v):
    r = []
    for j in range(3):
        a, b = (j + 1) % 3, (j + 2) % 3
        r.append(imul(minus(times((k[a], 0), v[b]), times((k[b], 0), v[a]))))
    return tuple(r)


def field(rnd):
    out = {}
    for k in product(range(-2, 3), repeat=3):
        neg = tuple(-a for a in k)
        if k <= neg:
            continue
        data = tuple((rnd.randrange(-5, 6), rnd.randrange(-5, 6)) for _ in range(3))
        out[k] = curl(k, data)
        out[neg] = tuple((r, -i) for r, i in out[k])
    assert all(wave_dot(k, v) == (0, 0) for k, v in out.items())
    return out


def advect(x, y):
    # The unprojected coefficients of -(x.grad)y.
    result = {}
    for p, u in x.items():
        for q, v in y.items():
            k = tuple(a + b for a, b in zip(p, q))
            d = imul(wave_dot(q, u))
            result[k] = tuple(
                minus(a, times(d, b)) for a, b in zip(result.get(k, ZERO), v)
            )
    return result


def work(x, y):
    return sum(a * c + b * d for (a, b), (c, d) in zip(x, y))


def modes():
    rnd = Random(314159)
    u, b = field(rnd), field(rnd)
    omega = {k: curl(k, v) for k, v in u.items()}
    uu = advect(u, u)
    uo, ou = advect(u, omega), advect(omega, u)
    bb, ub, bu = advect(b, b), advect(u, b), advect(b, u)
    nf = nm = active = 0
    for k in uu:
        # Leray pressure has zero curl and zero work on a solenoidal test.
        left = curl(k, uu[k])
        assert left == diff(uo[k], ou[k])
        active += left != ZERO
        rhs = diff(ub[k], bu[k])
        assert wave_dot(k, rhs) == (0, 0)
        nf += work(u.get(k, ZERO), diff(uu[k], bb[k]))
        nm += work(b.get(k, ZERO), rhs)
    assert active > 600 and nf == -nm != 0
    print("curl and induction Fourier coefficients", len(uu), "nonzero", active)
    print("fluid and magnetic nonlinear work", nf, nm)


if __name__ == "__main__":
    bounds()
    geometry()
    modes()
