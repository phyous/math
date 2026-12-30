"""Independent symbolic checks for matching.md; run via uv run --no-project --with sympy check.py."""

from sympy import (
    symbols,
    Function,
    I,
    diff,
    together,
    factor,
    simplify,
    series,
    Rational as Q,
    exp,
    hyper,
    cancel,
    Poly,
)

r, a, m, w, X, L, t, b, h, d, u, lam = symbols("r a m w X L t b h d u lam")


def check(expr, msg):
    z = factor(together(expr))
    assert z == 0, (msg, z)
    print("OK", msg)


# Conjugation of the M=0 radial operator to the angular one
S = Function("S")(u)
D = r * r + a * a
K = w * D - a * m
R = D * S.subs(u, I * r / a)
radial = (
    D * diff(R, r, 2)
    - 2 * r * diff(R, r)
    + ((K**2 + 4 * I * r * K) / D - 8 * I * w * r - lam) * R
)
angular = (
    (1 - u * u) * diff(S, u, 2)
    - 2 * u * diff(S, u)
    + (
        -a * a * w * w * (1 - u * u)
        - (m - 2 * u) ** 2 / (1 - u * u)
        + 4 * a * w * u
        - 2
        + 2 * a * m * w
        + lam
    )
    * S
)
check(
    radial + D * angular.subs(u, I * r / a),
    "radial-angular map for arbitrary separation constant",
)
# Quadrupole local solution via logarithmic derivative
l0 = (4 * r + I * a * m) / D
l = l0 + Q(2, 3) * I * w
lam2 = 4 - Q(10, 3) * m * a * w
result = (
    D * (diff(l, r) + l * l)
    - 2 * r * l
    + ((K**2 + 4 * I * r * K) / D - 8 * I * w * r - lam2)
)
check(result.subs(w, 0), "static flat quadrupole")
check(diff(result, w).subs(w, 0), "linear frequency correction")
# Perturb the far equation at fixed X
U = Function("U")(X)
U1 = I * (U / X - diff(U, X)) / 3 + U / 3


def op(z):
    return X**2 * diff(z, X, 2) - 2 * X * diff(z, X) + (X * X - 4 * I * X - 4) * z


u2 = cancel(-(op(U) - X * X * diff(U, X, 2)) / X**2)
expr = op(U1) + (Q(4, 3) - 4 * I / X) * U
check(
    expr.subs(diff(U, X, 3), diff(u2, X)).subs(diff(U, X, 2), u2),
    "inhomogeneous perturbation of unit-incident wave",
)
f = 1 + Q(2, 3) * I * X
check(
    (U1 / U).subs(U, X**4 * f).doit().series(X, 0, 1).removeO() + I / X - Q(5, 9),
    "+5/9 normalization from the far solution",
)
# Near expansion of MST wave, l=2, n=0.  n=-1 f_{-1}=O((L-2)^2) kills the gamma pole, n=1 first affects grade 2.
# f_1 contributes to A_inc and translation contributes exp(i b).
f1 = I * b * 5 * (3 + t) / 9
constant = 1 + Q(2, 3) * I * b + I * b - f1
check(
    constant.subs({t: I * m * h, b: w * a / h}) - 1 - Q(5, 9) * m * a * w,
    "+5/9 normalization from MST",
)
