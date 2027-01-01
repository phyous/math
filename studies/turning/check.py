"""Run with Python 3.10+. Exact rational enclosures and independent block solves."""

from fractions import Fraction as F
from math import factorial, isqrt
from random import Random


def atan_interval(k, n=40):
    """Alternating bounds on arctan(1/k)."""
    assert k > 1 and n % 2 == 0
    low = sum(F((-1) ** j, (2 * j + 1) * k ** (2 * j + 1)) for j in range(n))
    return low, low + F(1, (2 * n + 1) * k ** (2 * n + 1))


a, b = atan_interval(5)
c, d = atan_interval(239)
pi_lo, pi_hi = 16 * a - 4 * d, 16 * b - 4 * c
assert F("3.14159") < pi_lo < pi_hi < F("3.14160")


def threshold(n=100):
    """At x=0, P and -P' have series with summands s_j and j*s_j."""
    s = F(1)
    p = s
    derivative = F(0)
    for j in range(1, n + 1):
        s *= F((2 * j - 1) ** 2, 8 * j * j)
        p += s
        derivative += j * s
    # Bound |s_j| by 2^-j for j>n, including the derivative weight.
    k0 = pi_lo * p / (2 * (derivative + F(n + 2, 2**n))) - 1
    k1 = pi_hi * (p + F(1, 2**n)) / (2 * derivative) - 1
    assert F("5.8751858180203") < k0 < k1 < F("5.8751858180204")
    return k0, k1


def sqrt_interval(x, digits=20):
    q = 10**digits
    y = isqrt((x.numerator * q * q) // x.denominator)
    return F(y, q), F(y + 1, q)


def tanh_lower(x):
    assert x > 0
    t = sum((2 * x) ** j / factorial(j) for j in range(25))
    return (t - 1) / (t + 1)


def certificate(z, eps, h, alpha):
    """All errors are taken against the claimed lower bound in (27), L=1."""
    assert 0 < eps < 1 and 0 < 2 * h < z and z + eps < 1
    m0 = z * (1 - eps)
    B0 = 1 / (1 - m0)
    B1 = 1 / (1 - m0 - 2 * eps)
    T = B0 * z
    g = 1 - (B1 - 1) ** 2 + (1 - 2 * eps) * T**2
    assert F(1, 16) < g < 1 and B1 > B0 > 1
    # Lower bound (25), replacing sqrt(g) by 1 just in the argument.
    db = sqrt_interval(g)[0] * (1 - eps) * tanh_lower(3 * T / 2) / 3
    D = (B1 - 1) / 2
    omega = F(9, 4) * D * B1 * h / (g * g)
    a = 2 * B1**3 * (2 * h + h * h)
    error = a + 4 * sqrt_interval(D * B1 * h)[1] + B1 * h
    # A lower bound for pi/(pi/(1+K)+alpha), increasing in pi and K.
    angular = 1 / (1 / (1 + K0) + alpha / pi_lo)
    assert 0 < omega < 1 and a <= alpha**2 * db and error < db and angular > 1
    # The complete expression rises with db. Use db lower in both terms.
    num = 2 * ((angular - 1) * db - angular * error)
    assert num > 0
    return {
        "min B": B0,
        "max B": B1,
        "min T": T,
        "min g": g,
        "min db": db,
        "max omega": omega,
        "max a": a,
        "max error": error,
        "min angular": angular,
        "min ratio": 1 + num / B1,
        "min coefficient": num / (B1 - 1),
    }


def verify_walls():
    assert tanh_lower(F("1.19998")) > F("0.8336")
    cert = certificate(F(4, 9), F(1, 10**5), F(1, 10**10), F(1, 10**4))
    for key, x in cert.items():
        print(key, format(float(x), ".13g"))
    for key, bound in [
        ("min B", "1.79998"),
        ("min T", ".79999"),
        ("min g", ".9998"),
        ("min db", ".2777"),
        ("min angular", "6.873"),
        ("min ratio", "2.81"),
    ]:
        assert cert[key] > F(bound)
    for key, bound in [
        ("max B", "1.80006"),
        ("max omega", "2e-10"),
        ("max a", "2.34e-9"),
        ("max error", ".000035"),
    ]:
        assert cert[key] < F(bound)
    assert 1 + 2 * ((F("6.873") - 1) * F(".2777") - F("6.873") * F(".000035")) / F(
        "1.80006"
    ) > F("2.81")
    print("width parameter, certified lower coefficient (display rounded)")
    for n in [3, 5, 10, 20, 50, 100, 200, 500, 1000, 10000]:
        z = F(1, n)
        cert = certificate(z, z**2 / 10**5, z**4 / 10**10, z / 10**4)
        val = cert["min coefficient"]
        print(z, format(float(val), ".12g"))
        assert 0 < val < K0
    assert val > F("5.87518")


def dot(a, b):
    assert len(a) == len(b)
    return sum(x * y for x, y in zip(a, b))


def mv(a, x):
    return [dot(r, x) for r in a]


def transpose(a):
    return list(zip(*a))


def mul(a, b):
    return [mv(transpose(b), row) for row in a]


def plus(a, b, k=F(1)):
    assert len(a) == len(b)
    return [[x + k * y for x, y in zip(r, s)] for r, s in zip(a, b)]


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def solve(a, b):
    """Gaussian elimination, independent of the Schur formula."""
    n = len(b)
    t = [list(row) + [rhs] for row, rhs in zip(a, b)]
    for j in range(n):
        k = next(k for k in range(j, n) if t[k][j])
        t[j], t[k] = t[k], t[j]
        t[j] = [x / t[j][j] for x in t[j]]
        for i in range(n):
            if i != j:
                t[i] = [x - t[i][j] * y for x, y in zip(t[i], t[j])]
    return [row[-1] for row in t]


def inv(a):
    return transpose([solve(a, c) for c in eye(len(a))])


def block_test():
    rng = Random(57123)

    def rand(m, n):
        return [
            [F(rng.randrange(-9, 10), rng.randrange(1, 5)) for _ in range(n)]
            for _ in range(m)
        ]

    def gram(n):
        a = rand(n, n)
        return plus(mul(a, transpose(a)), eye(n))

    t0 = F(9, 4)
    count = negative = positive = 0
    for n, m in [(1, 1), (3, 1), (2, 4), (5, 3)]:
        for i in range(9):
            K = gram(n)
            M = gram(n)
            C = rand(m, n)
            d = rand(n, 1)
            d = [row[0] for row in d]
            if not any(d):
                d[0] = F(1)
            norm = dot(d, solve(K, d))
            base = inv(plus(K, M, t0))
            S0 = gram(m) if i % 2 else eye(m)
            L0 = plus(S0, mul(C, mul(base, transpose(C))), -t0)
            for q in [F(1, 1000), F(1, 8), F(1), F(5), F(800)]:
                t = t0 + q
                A = plus(K, M, t)
                L = plus(L0, eye(m), q)
                J = [list(r) + [-t * c for c in s] for r, s in zip(A, transpose(C))]
                J.extend(list(r) + list(s) for r, s in zip(C, L))
                direct = solve(J, d + [F(0)] * m)
                response = dot(d, direct[:n])
                G = inv(A)
                g = mv(G, d)
                y = mv(C, g)
                S = plus(L, mul(C, mul(G, transpose(C))), t)
                delta = mul(G, mul(K, base))
                test = plus(plus(S0, eye(m), q), mul(C, mul(delta, transpose(C))), q)
                assert S == test
                assert response == dot(d, g) - t * dot(y, solve(S, y))
                assert -t0 * norm < q * response <= q * norm
                positive += response > 0
                negative += response < 0
                count += 1
    print("exact mixed systems", count, "negative", negative, "positive", positive)
    assert negative and positive and count == 180


if __name__ == "__main__":
    K0, K1 = threshold()
    print("threshold coefficient", format(float(K0), ".14f"))
    verify_walls()
    block_test()
