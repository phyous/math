"""Rational identity checks for the two projected Coulomb branches.

See radial.md and matching.md. Small b means a formal series with d=0.
At n=-k remove (2b/z)^k and keep the static and linear terms.
The symbol t is left indeterminate throughout, including the integer L limit.
"""

import sympy as s

eta, t, k, z, b, X = s.symbols("eta t k z b X")
I = s.I


def check(expr):
    assert s.cancel(expr) == 0, s.factor(expr)


def ratio(u, j):
    return (j + 1 - u) * (t - u + j - 1) / (j * (j - 1 - 2 * u))


def beta(u, j):
    return 8 * t / (u * (u + 1)) * (1 / (u - j) - 1 / u)


def kummer(u, j):
    return (u + 3 - j) / (u + 1 - j)


def shifts(u):
    f1 = (u + 3) ** 2 * (u + 1 + t) / ((u + 1) ** 2 * (2 * u + 1))
    fm1 = (u - 2) ** 2 * (u - t) / (u**2 * (2 * u + 1))
    C11 = (2 * u + 1) * (u + 1 - t) * (1 - u) * f1 / ((u + 1 + t) * (u + 3))
    Dm11 = -(2 * u + 1) * (u + 2) * fm1 / (u - 2)
    return s.cancel(C11 - Dm11), s.cancel(f1 + fm1)


def pole_free(expr, u):
    result = s.cancel(expr).subs(eta, u)
    assert not result.has(s.nan, s.zoo, s.oo)
    return result


def verify():
    # alpha_{-k}, beta_{-k} at d=0 and nu=eta+O(b²)
    u = eta - k
    alpha = 2 * I * (u - 1) ** 2 * (u + 1 - t) / ((u + 1) * (2 * u + 3))
    b0 = u * (u + 1) - eta * (eta + 1)
    b1 = 8 * t * (1 / (u * (u + 1)) - 1 / (eta * (eta + 1)))
    # Gamma ratio on stepping from 1-k to -k. Remove 2b/z.
    coulomb = I * (2 * u + 3) * (2 * u + 2) / (4 * (u - 1))
    check(-alpha / b0 * coulomb - ratio(eta, k))
    check(-b1 / b0 - beta(eta, k) + beta(eta, k - 1))
    check(2 * (u + 3) / (2 * u + 2) - kummer(eta, k))
    q, incident = shifts(eta)
    dq = q.subs(eta, -3) - q.subs(eta, 2)
    check(dq + 10 * t / 9)
    check(incident.subs(eta, 2) - 5 * (3 + t) / 9)
    # Check the relative wave prefactor from the pole residues.
    # Gamma(-2L-1)/Gamma(2-L) at L=2, Gamma(L+3)/Gamma(2L+1) -> 1.
    check(
        s.limit(s.gamma(-2 * eta - 1) / s.gamma(2 - eta), eta, 2) + s.Rational(1, 240)
    )
    prod = s.prod(t + j for j in range(-2, 3))
    # Each row is static coefficient, coefficient multiplying i*b and i*z.
    coeff = s.Integer(1)
    rows = []
    for j in range(6):
        if j:
            coeff *= ratio(eta, j)
        rows.append(
            [pole_free(coeff * piece, 2) for piece in (1, beta(eta, j), kummer(eta, j))]
        )
    check(rows[5][0] - prod / 240)
    # For every k >= 6 the static products agree one step further.
    check(ratio(s.Integer(2), k) - ratio(s.Integer(-3), k - 5))
    # For k>=5 the Kummer correction agrees and the diagonal offset
    # is exactly the change in the matching constants.
    check(kummer(s.Integer(2), k) - kummer(s.Integer(-3), k - 5))
    check(beta(s.Integer(2), k) - beta(s.Integer(-3), k - 5) - dq)
    # All tail terms cancel between the two branches before setting t=±m.
    # Sum the only five remaining indices, including the two resonant terms.
    F = sum(
        (2 * b / z) ** j * (g + I * b * B + I * z * Z)
        for j, (g, B, Z) in enumerate(rows[:5])
    )
    check(F - 1 - 5 * I * z / 3)
    check(
        (F - I * X - I * b * incident.subs(eta, 2)).subs(z, X + b)
        - (1 + 2 * I * X / 3 - 5 * I * b * t / 9)
    )
    print(
        "PASS negative-index recurrence, both resonances, two-branch tail cancellation for all k, incident normalization"
    )


if __name__ == "__main__":
    verify()
