"""Independent exact Fourier check of the transformed stochastic pressure.
Factor i and the scalar Fourier coefficients out of each shift.
"""

from fractions import Fraction as Q
from itertools import product
from random import Random


def plus(*vectors):
    return tuple(sum(a) for a in zip(*vectors))


def times(k, u):
    return tuple(k * a for a in u)


def dot(u, v):
    return sum(x * y for x, y in zip(u, v))


def perp(x, u):
    """Remove component of u in direction x."""
    if dot(x, x) == 0:
        return u
    return plus(u, times(-Q(dot(x, u), dot(x, x)), x))


def cross(x, u):
    return (
        x[1] * u[2] - x[2] * u[1],
        x[2] * u[0] - x[0] * u[2],
        x[0] * u[1] - x[1] * u[0],
    )


def test(n=480):
    rng = Random(120781)

    def rand(scale):
        return tuple(rng.randint(-scale, scale) for _ in range(3))

    total = negative = zero = 0
    for i in range(n):
        q = rand(4)
        e = cross(q, rand(2))
        if dot(e, e) == 0:
            continue
        x = (q, times(-2, q), (0, 0, 0), rand(8), rand(10**6))[i % 5]
        u = perp(x, rand(9))

        def D(x, q, u, e=e):
            return times(dot(x, e), u)

        def A(x, q, u):
            return perp(plus(x, q), D(x, q, u))

        def B(x, q, u, e=e):
            out = plus(x, q)
            return times(dot(q, u), plus(perp(out, e), times(-1, e)))

        def comp(K, L, r, s, x=x, u=u):
            return K(plus(x, s), r, L(x, s, u))

        for Q1, Q2 in product((q, times(-1, q)), repeat=2):

            def m(K, L, a=Q1, b=Q2):
                return comp(K, L, a, b)

            direct = plus(m(A, A), m(D, D), times(-2, m(D, A)))
            reduced = plus(m(B, B), m(B, D), times(-1, m(D, B)))
            assert direct == reduced
            negative += direct != (0, 0, 0)
            for p in (Q1, Q2):
                output = plus(x, p)
                zero += output == (0, 0, 0)
                assert A(x, p, u) == plus(D(x, p, u), B(x, p, u))
            comm = plus(comp(B, D, Q1, Q2), times(-1, comp(D, B, Q2, Q1)))
            assert dot(comm, comm) <= dot(e, e) ** 2 * dot(q, q) ** 2 * dot(u, u)
            total += 1
    print(
        "Ordered projected shifts", total, "zero modes", zero, "nonzero drift", negative
    )
    assert total > 1500 and negative > 400 and zero > 150


if __name__ == "__main__":
    test()
