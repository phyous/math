# /// script
# requires-python = ">=3.12"
# dependencies = ["mpmath==1.4.1"]
# ///
"""Independent first-gradient test. Run with uv run --python 3.12 challenge.py."""

import itertools
from fractions import Fraction as Q

import mpmath as mp

# Density unit rho_l, energy and length units B=ell=1.
r = Q(1, 10)
D = 1 - r
a = 5
u = [0, 1]
p = [0, 1, -1]


def multiply(f, g):
    out = [0] * (len(f) + len(g) - 1)
    for i, s in enumerate(f):
        for j, t in enumerate(g):
            out[i + j] += s * t
    return out


def diff(f):
    return [(k + 1) * t for k, t in enumerate(f[1:])]


def calc(f, x):
    return sum(t * x**k for k, t in enumerate(f))


def integrals(f):
    """Integral and log moments by monomials, independently of beta functions."""
    I = L = M = Q(0)
    harmonic = 0
    for j, v in enumerate(f, 1):
        harmonic += Q(1, j)
        I += Q(v, j)
        L -= Q(v, j * j)
        M -= Q(v, j) * harmonic
    return I, L, M


def exact(c):
    W = multiply(multiply(p, p), [1, a, -a])
    wpp = diff(diff(W))
    liquid = 1 / (calc(wpp, 1) / D**2)
    vapor = 1 / (r**2 * calc(wpp, 0) / D**2)
    # dP/drho=rho W'', kappa=(rho^2 W'')^(-1)
    A = -1 - calc(diff(wpp), 1) / (D * calc(wpp, 1))
    assert A == r * vapor / liquid - 1 == 9
    stress = multiply(multiply(p, [1, a, -a]), [2 * (1 - c), 4 * c])
    tension, L, M = integrals(stress)
    assert tension == Q(2, 3)
    I, l, m = integrals([1])
    ze = ((c - 1) * l + (c + 1) * m) / I
    zs = ((c - 1) * L + (c + 1) * M) / tension
    assert ze - zs == c / 30
    assert liquid * tension * A / 2 == Q(243, 200)
    return ze, zs, liquid, A


def real(q):
    return mp.mpf(q.numerator) / q.denominator


mp.mp.dps = 55
R = real(r)
G = mp.mpf(2) / 3


def numerical(c):
    z_eq, z_st, kappa, A = map(real, exact(c))
    s = real(c)

    def W(x):
        y = x * (1 - x)
        return y**2 * (1 + a * y)

    def profile(q):
        x = 1 / (1 + mp.exp(q))
        return x, q + s * mp.log(x * (1 - x)), 1 + s * (2 * x - 1)

    def mass(q):
        x, z, _jac = profile(q)
        return z * x * (1 - x)

    def stress(q, order):
        x, z, jac = profile(q)
        return z**order * 2 * W(x) * jac

    # The finite logit interval here gives a diagnostic, not an interval proof.
    nodes = [-92, -30, -8, 0, 8, 30, 92]
    eq = mp.quad(mass, nodes)
    gamma = mp.quad(lambda q: stress(q, 0), nodes)
    centroid = mp.quad(lambda q: stress(q, 1), nodes) / gamma
    assert max(abs(eq - z_eq), abs(centroid - z_st), abs(gamma - G)) < mp.mpf("1e-32")
    delta = eq - centroid

    def energy(rho):
        return W((rho - R) / (1 - R))

    def state(rho):
        chem = mp.diff(energy, rho)
        return chem, rho * chem - energy(rho)

    def residual(H):
        def balances(x, y):
            mx, px = state(x)
            my, py = state(y)
            return mx - my, px - py - gamma * H * (1 - H * delta)

        x, y = mp.findroot(balances, (1, R))
        assert abs(x - 1) + abs(y - R) < mp.mpf("0.01")
        P = kappa * state(y)[1]
        h = kappa * gamma * H
        Z = delta / (kappa * gamma)
        mixed = (
            P * (-2 + 2 * R + R * A * P)
            + 2 * h * R * (1 + A * P)
            + h**2 * R * (A - 2 * Z - 2 * A * P * Z)
        )
        return abs(mixed / h**2)

    for sign in (-1, 1):
        vals = [residual(sign * mp.mpf(10) ** (-j)) for j in (5, 7, 9)]
        assert all(95 < b / c1 < 105 for b, c1 in itertools.pairwise(vals))
    print(
        f"c={c!s:>5}, gamma={float(gamma):.8f}, delta={float(delta):+.8f}, "
        f"|E19|/h^2 at H=1e-9 is {float(vals[-1]):.3g}"
    )


if __name__ == "__main__":
    for n in range(-30, 31):
        exact(Q(n, 31))
    for n in (-9, -5, 0, 5, 9):
        numerical(Q(n, 10))
    print("61 exact moment tests and 30 chemical-equilibrium solves passed")
