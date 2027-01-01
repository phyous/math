# /// script
# requires-python = ">=3.12"
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact Kasner tests. Run with uv run check.py.

Compute the curvature from the orthonormal frame connection. Contract a
linearized Riemann plane wave directly in four dimensions. Independently
propagate a complex Gaussian Hessian in comoving spatial coordinates and
integrate its squared envelope in the shrinking observation units.
"""

from itertools import product
from math import factorial
from sympy import I, Matrix, Rational as F, diag, eye, im, simplify, sqrt

indices = range(4)
metric = (-1, 1, 1, 1)
ray = (-1, 1, 0, 0)
xi = (1, 1, 0, 0)


def kasner(u):
    Q = u * u + u + 1
    p = (0, F(u * (u + 1), Q), F(u + 1, Q), F(-u, Q))
    return Q, p


def frame(p):
    # ∇_c e_b = Gamma(a,c,b) e_a. Every nonzero entry has time power -1.
    def gamma(a, c, b):
        if c == 0:
            return 0
        if (a == c and b == 0) or (a == 0 and b == c):
            return p[c]
        return 0

    C = {}
    for a, b, c, d in product(indices, repeat=4):
        val = -int(c == 0) * gamma(a, d, b) + int(d == 0) * gamma(a, c, b)
        for k in indices:
            val += gamma(k, d, b) * gamma(a, c, k) - gamma(k, c, b) * gamma(a, d, k)
            val -= (gamma(k, c, d) - gamma(k, d, c)) * gamma(a, k, b)
        C[a, b, c, d] = metric[a] * val
    for b, d in product(indices, repeat=2):
        assert sum(metric[a] * C[a, b, a, d] for a in indices) == 0
    return C


def symbol(C, H):
    value = 0
    for (a, b, c, d), w in C.items():
        double = (
            xi[b] * xi[c] * H[a, d]
            + xi[a] * xi[d] * H[b, c]
            - xi[a] * xi[c] * H[b, d]
            - xi[b] * xi[d] * H[a, c]
        )
        value += w * metric[a] * metric[b] * metric[c] * metric[d] * double
    return value


def test_scalar(u):
    Q, p = kasner(u)
    C = frame(p)
    tide = Matrix(
        4,
        4,
        lambda b, d: sum(
            C[a, b, c, d] * ray[a] * ray[c] for a, c in product(indices, repeat=2)
        ),
    )
    expected = F(u * (u + 1) * (2 * u + 1), Q * Q)
    assert tide[2, 2] == expected and tide[3, 3] == -expected
    B = sum(
        metric[b] * metric[d] * tide[b, d] ** 2 for b, d in product(indices, repeat=2)
    )
    assert B == 2 * expected**2
    plus = diag(0, 0, 1, -1)
    cross = Matrix.zeros(4, 4)
    cross[2, 3] = cross[3, 2] = 1
    assert symbol(C, plus) == -8 * expected
    assert symbol(C, cross) == 0
    for e in eye(4).columnspace():
        pure = Matrix(xi) * e.T + e * Matrix(xi).T
        assert symbol(C, pure) == 0
        assert symbol(C, plus + pure) == symbol(C, plus)
    # At t=1, d/dlambda = -t^{-p1} d/dt along the marked ray.
    power = 4 * (1 + p[1])
    coeff = B
    for j in range(6, 17):
        assert coeff == B * (1 + p[1]) ** (j - 6) * factorial(j - 3) / 6
        assert coeff * symbol(C, plus) != 0
        coeff *= power
        power += 1 + p[1]
    return B


def propagation(u, n, W):
    # t = 2^(-nQ). Evaluate all powers using the integer numerator.
    Q, p = kasner(u)

    def power(a):
        e = n * Q * a
        assert e == int(e)
        return F(1, 2) ** int(e)

    t = power(1)

    def integral(a):
        assert a != -1
        return (1 - power(1 + a)) / (1 + a)

    # Transverse Hessian of sqrt(sum k_i² t^{-2p_i}) at k=(1,0,0).
    exponents = [p[1] - 2 * p[a] for a in (2, 3)]
    D = diag(0, *(integral(e) for e in exponents))
    Z0 = W + I * eye(3)
    U = eye(3) + D * Z0
    V = Z0 * U.inv()
    V = V.applyfunc(simplify)
    assert V == V.T
    Im = V.applyfunc(im)
    assert all(Im[:k, :k].det() > 0 for k in (1, 2, 3))
    jac = simplify(U.det() * U.det().conjugate())
    assert simplify(jac * Im.det()) == 1
    # Gaussian intensity transported by the wave equation in the
    # comoving variables. Its squared envelope integrates to det(Im V)^(-1/2).
    intensity = 1 / (power(1 - p[1]) * sqrt(jac))
    observed = simplify(t ** (-2) * intensity / sqrt(Im.det()))
    assert observed == 1 / power(3 - p[1])
    for j in (6, 7, 8, 12):
        # The contraction symbol has four powers of ray tangent from
        # B, j−6 from derivatives of B, and two from the curvature wave.
        symbol_ratio = t ** (2 * j) * power(-j * (1 + p[1]))
        gain2 = observed * symbol_ratio**2
        predicted = F(2) ** (n * (2 * Q + 1 - 2 * j))
        assert gain2 == predicted
        assert (gain2 > 1) == (j < Q + F(1, 2))


def main():
    matrices = (
        Matrix.zeros(3, 3),
        Matrix([[2, 1, 3], [1, -1, 2], [3, 2, 1]]),
        Matrix([[3, -4, 2], [-4, 5, -7], [2, -7, -2]]),
    )
    for u in (2, 3, 5, 10):
        B = test_scalar(u)
        for n in (1, 2, 4):
            for W in matrices:
                propagation(u, n, W)
        Q, _ = kasner(u)
        print("u", u, "tide square", B, "critical order", F(2 * Q + 1, 2))
    # Limiting amplitude gain for p=(6,3,-2)/7 in 14 log-2 echoes.
    for m in (0, 1, 2, 3, 4, 5):
        print(
            "echo",
            14 * m,
            "gains j=6,7,8",
            *(F(2) ** ((15 - 2 * j) * m) for j in (6, 7, 8)),
        )


if __name__ == "__main__":
    main()
