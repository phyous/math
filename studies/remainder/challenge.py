"""Exact arithmetic inverse Laplace witness for Qi 12.1."""

from fractions import Fraction as Q
from math import comb, factorial, prod


def witness(a, s, c0, N=32):
    bern = [Q(1)]
    for n in range(1, s + 2 * N + 1):
        bern.append(-sum(comb(n + 1, j) * x for j, x in enumerate(bern)) / (n + 1))

    def zeta(n):
        return abs(bern[n]) * Q(2 ** (n - 1), factorial(n))

    c = [Q(0)]
    b = [Q(1)]
    for i in range(1, N + 1):
        b.append(
            zeta(s + 2 * i)
            / zeta(s)
            * Q(prod(range(a, a + 2 * i)) * c0 ** (2 * i), (4 * a) ** (2 * i))
        )
        c.append(b[i] - sum(Q(j, i) * c[j] * b[i - j] for j in range(1, i)))
    v = sum((-1) ** (i + 1) * c[i] / factorial(2 * i - 1) for i in range(1, N + 1))
    k = N + 1
    T = Q(20, 3)
    u = (
        2**k
        * Q(prod(range(a, a + 2 * k)), a ** (2 * k))
        * T ** (2 * k)
        / factorial(2 * k - 1)
    )
    r = 2 * T * T * (1 + Q(1, a)) * (Q(1, 2 * k) + Q(1, a)) ** 2
    assert r < 1
    return v, u / (1 - r)


if __name__ == "__main__":
    for a, s, c0 in [(34, 2, 69), (75, 2, 79), (500, 4, 79), (10000, 6, 79)]:
        v, u = witness(a, s, c0)
        print(a, s, c0, float(v), float(u))
        assert v + u < -Q(1, 1000)


def interval_witness(a, s, c0, N=32):
    """All Gamma shapes >= a using nonpositive Bernstein coefficients."""
    bern = [Q(1)]
    for n in range(1, s + 2 * N + 1):
        bern.append(-sum(comb(n + 1, j) * x for j, x in enumerate(bern)) / (n + 1))

    def zeta(n):
        return abs(bern[n]) * Q(2 ** (n - 1), factorial(n))

    def mul(x, y):
        z = [Q(0)] * (len(x) + len(y) - 1)
        for i, u in enumerate(x):
            for j, v in enumerate(y):
                z[i + j] += u * v
        return z

    c = [[]]
    b = [[]]
    coeff = [Q(0)] * (2 * N)
    for i in range(1, N + 1):
        bi = [zeta(s + 2 * i) / zeta(s) * Q(c0, 4) ** (2 * i)]
        for h in range(1, 2 * i):
            bi = mul(bi, [1, Q(h, a)])
        b.append(bi)
        ci = bi[:]
        for j in range(1, i):
            for h, x in enumerate(mul(c[j], b[i - j])):
                ci[h] -= Q(j, i) * x
        c.append(ci)
        for j, x in enumerate(ci):
            coeff[j] += (-1) ** (i + 1) * x / factorial(2 * i - 1)
    D = len(coeff) - 1
    beta = [
        sum(coeff[l] * Q(comb(j, l), comb(D, l)) for l in range(j + 1))
        for j in range(D + 1)
    ]
    v, u = witness(a, s, c0, N)
    assert beta[D] == v and max(beta) + u < -Q(1, 1000)
    assert max(beta) < -Q(1789, 100000) and u < Q(3, 10**9)
    print(a, s, c0, "upper certificate", float(max(beta) + u))


if __name__ == "__main__":
    interval_witness(34, 2, 69)
