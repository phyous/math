# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0","scipy==1.18.1"]
# ///
"""Independent grid check using angular mass as weights. Numerical only.
Also computes the exact extremal moment gaps by elimination.
"""

import numpy as np
from scipy.optimize import linprog


def grid(A, n=3000, tail=True, full=True):
    s = np.array([-0.25, -0.65, 0.88])
    x = np.linspace(1 / A, 1, n)
    c = np.r_[
        np.linspace(1, 1 / 0.88, n // 3),
        np.linspace(1 / 0.88, 1 / 0.65, n // 3),
        np.linspace(1 / 0.65, 4, n // 3),
        np.linspace(0, 1 / A, n // 4)[1:] if tail else [],
    ]
    X = np.r_[x, x, c]
    I = np.eye(3)[np.repeat([0, 1, 2], [n, n, len(c)])].T
    P, Q, C = I
    delta = 57 / 673
    R = (Q - P) / delta  # differences, no core
    U = P + C
    D = R - U
    z = X**2 * s[:, None] ** 2
    a = np.sqrt(np.maximum(1 - z, 0))
    b = 2 / 3 * (a + 1 / (1 + a)) * X**2 / np.maximum(1, z)
    k = a * X**2
    v = (
        2 / 3 * (1 - a**3)
        + 2 * (1 - a)
        + 2 * np.log((1 + a) / 2)
        + np.log(np.maximum(1, z))
    ) / 3
    # L vector weighted by X^2
    # Equal enclosed mass, density & potential exterior. Unknown positive beta determined from b at b.
    beta = -s[2] * b[2] * U
    eq = [R * X**j for j in (0, 1, 3)]
    r = [0] * 3
    for j in [0, 1]:
        eq.append(s[j] * b[j] * U + beta)
        r.append(s[j] - s[2])
    for w in [b, k] if full else [b]:
        for row in w:
            eq.append(D * row)
            r.append(-1)
    for j in [0, 1]:
        eq.append(D * (v[j] - v[2]))
        r.append((s[2] ** 2 - s[j] ** 2) / 2)
    eq.append((v[1] - v[2]) * U + (s[1] - s[2]) * beta)
    r.append(-0.020001 + 0.5 * (s[1] - s[2]) ** 2)
    eq = np.array(eq)
    r = np.array(r)
    # Whiten the constraints and scale to unit RMS. QR avoids forming
    # the squared condition number of the Gram matrix.
    Z, W = np.linalg.qr(eq.T, mode="reduced")
    scale = np.sqrt(len(X))
    model = linprog(
        U,
        A_eq=scale * Z.T,
        b_eq=scale * np.linalg.solve(W.T, r),
        bounds=(0, None),
        method="highs",
        options={
            "dual_feasibility_tolerance": 1e-9,
            "primal_feasibility_tolerance": 1e-9,
        },
    )
    assert model.success, model.message
    residual = max(abs(eq @ model.x - r))
    print(A, "mass", model.fun, "beta", s[2] + beta @ model.x, "res", residual)
    assert residual < 1e-7
    return model.fun


def moment_tests():
    # Polynomial moment bounds by exact elimination. No quadrature nodes
    # or prespecified polynomial coefficients are used.
    from fractions import Fraction as F

    for u, v, k, expected in [
        (0, 0, 5, 698544),
        (1, 1, 4, 582120),
        (1, 0, 4, 158760),
        (0, 1, 4, 158760),
    ]:

        def m(i, u=u, v=v):
            return F(1, 1 + i + u) - (F(1, 2 + i + u) if v else 0)

        gram = [[m(i + j) for i in range(k + 1)] for j in range(k + 1)]
        for r in range(k):
            assert gram[r][r] > 0
            for j in range(r + 1, k + 1):
                factor = gram[j][r] / gram[r][r]
                for t in range(r, k + 1):
                    gram[j][t] -= factor * gram[r][t]
        gap = gram[k][k]
        assert gap == F(1, expected)
        # Degrees of the nonnegative test functions for node weights.
        order = 2 * k + u + v
        assert 2 * (k - 1) + u + v <= order - 1
        if u + v > 0:
            assert 2 * k + u + v - 1 == order - 1
        print("moment", order, ("upper" if v else "lower"), gap)


if __name__ == "__main__":
    moment_tests()
    for A, lower in [(15, 37.6387159216), (29, 16.8895424424)]:
        mass = grid(A, 4500)
        assert lower - 1e-5 < mass < lower + 0.003
