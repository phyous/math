"""Independent exact B9 check. Run with Python 3 and SymPy 1.14, no project imports."""

from math import comb

import sympy as sp

A, v, u, s, H = sp.symbols("A v u s H", real=True)
X, U, L, r, w, x = sp.symbols("X U ell r w x", real=True)
I = sp.I
h2 = (1 - s * A**2) ** 2 + 4 * A**2
D = u**-2 + A**2
L0, L1 = H, A * (s - 4 - s**2 * A**2 + 2 * u)
V0 = (2 * u - u**2 - s) * (1 - (s + 2 * u) * A**2)
V1 = (2 * u - u**2 - s) * 2 * (s + 2 * u) * A * H


def reduced(expr):
    num, den = sp.fraction(sp.cancel(expr))
    assert not den.has(H)
    return sp.factor(sp.rem(num, H**2 - h2, H) / den)


def radial(m):
    # Divide off i^(number of time derivatives), i for m=1 and
    # D^(m/2) exp(-im phi). What remains has the form a+i U b.
    # Here U = dr/dT, U^2=V, and u=1/r.
    if m == 2:
        state = (sp.S.One, sp.S.Zero, sp.S.Zero, sp.S.Zero)
    else:
        state = (
            2 * A,
            sp.S.Zero,
            -4 * H / 3 - 2 * A**2 * H / (3 * D),
            -2 * A**2 / (3 * u * D),
        )

    def step(a, b, third, fourth):
        def deriv(f):
            return sp.diff(f, u)

        def add(p, q, V, L, base):
            j = (
                -(u**2) * (V * deriv(q) + deriv(V) * q / 2)
                + m * (V * q / u - L * p) / D
            )
            k = base * (u**2 * deriv(p) - m * p / (u * D)) - m * L * q / D
            return j, k

        j0, k0 = add(a, b, V0, L0, 1)
        j1, k1 = add(a, b, V1, L1, 0)
        j2, k2 = add(third, fourth, V0, L0, 1)
        return tuple(map(reduced, (j0, k0, j1 + j2, k1 + k2)))

    second = step(*step(*state))
    third = step(*second)
    a, b, c, d = second
    p, q, y, z = third
    # Re[i conj(F'') F'''] = - D^m (a2 a3 + V b2 b3).
    fac = -m * D**m / (64 * u**2)
    return reduced(fac * (a * p + V0 * b * q)), reduced(
        fac * (c * p + a * y + V1 * b * q + V0 * (d * q + b * z))
    )


def verify_geodesic():
    # ST (22)-(23), length unit pM. v multiplies both proper-time speeds.
    delta = D - 2 * v**2 / u
    J = v * (H + v * (L1 - 2 * A * u))
    E = 1 + v**2 * (-s + s**2 * (A**2 - 2 * v * A * H)) / 2
    P = E * D - A * J
    equations = [
        (u**4 * (P**2 - delta * (u**-2 + (A * E - J) ** 2)) - v**2 * (V0 + v * V1), 3),
        (u**2 * (A * (J - A * E) * delta + D * P) - delta, 1),
        (u**2 * ((J - A * E) * delta + A * P) * D - v * (L0 + v * L1) * delta, 2),
    ]
    for residual, order in equations:
        poly = sp.expand(residual)
        assert all(reduced(poly.coeff(v, j)) == 0 for j in range(order + 1))


def verify_source(m):
    # ST (25), (27), (29), (31). Drop their angular factor sqrt(2pi)
    # together with its reciprocal in the A coefficients. Drop common S_*.
    d = r**2 + A**2
    c = v * w * A
    P = d + v * (r**2 * U - A * L)
    Cnn = P**2 / (4 * r**6)
    Cmn = -P * I * (A - v * L) / (2 * sp.sqrt(2) * r**5)
    Cmm = -((A - v * L) ** 2) / (2 * r**4)
    rho = 1 / (r - I * A * x)
    ss = sp.sqrt(1 - x * x)
    harm = (1 + x) ** 2 if m == 2 else 2 * (1 + x) * ss
    S = harm * (1 + sp.Rational(2, 3) * c * (x - sp.Rational(m, 3)))
    # Castillo et al. (2.21)-(2.22) in full solid-angle normalization.
    angular = (
        sp.diff((1 - x * x) * sp.diff(S, x), x)
        + (
            -(c**2) * (1 - x * x)
            - (m - 2 * x) ** 2 / (1 - x * x)
            + 4 * c * x
            - 2
            + 2 * c * m
            + 4
            - 10 * m * c / 3
        )
        * S
    )
    norm = sp.Rational(5, 32) * sp.integrate(S**2, (x, -1, 1)) - 1
    for residual in (angular, norm):
        assert sp.simplify(residual.subs(v, 0)) == 0
        assert sp.simplify(sp.diff(residual, v).subs(v, 0)) == 0

    def adj(f, j):
        return -ss * sp.diff(f, x) + (-m / ss + c * ss + j * x / ss) * f

    term = adj(rho ** (-4) * adj(rho**3 * S, 2), 1).subs(x, 0)
    ang = adj(S, 2).subs(x, 0)
    eq = S.subs(x, 0)
    k_over_delta = v * w - A * m / d  # K/Delta
    Ann0 = -2 * Cnn * r**3 * term / d**2
    Amn1 = 2 * sp.sqrt(2) * Cmn * r**3 * ang / d
    Amn0 = Amn1 * (I * k_over_delta + 2 / r)
    Amm2 = -(r**2) * Cmm * eq
    Amm1 = 2 * Amm2 * (I * k_over_delta + 1 / r)
    Amm0 = Amm2 * (
        -I * sp.diff(k_over_delta, r) - k_over_delta**2 + 2 * I * k_over_delta / r
    )
    R = d**2 / (r + I * A) ** m * (1 + v * w * (2 * I * r / 3 + 5 * m * A / 9))

    # Differentiate before restricting to particle, factoring d^(m/2) throughout.
    def derivative(f):
        return sp.diff(f, r) + m * r * f / d

    raw = (
        R * (Ann0 + Amn0 + Amm0)
        - derivative(R) * (Amn1 + Amm1)
        + derivative(derivative(R)) * Amm2
    ) / (-6)
    base = sp.factor(raw.subs(v, 0))
    lead = sp.factor(sp.diff(raw, v).subs(v, 0))
    fw = sp.factor(sp.diff(lead, w))
    corr = lead.subs(w, 0) + I * U * derivative(fw) + m * L * fw / d
    expected = 0 if m == 2 else 2 * A**2 * (r * U - I * L) / (3 * d) - 4 * I * L / 3
    assert base == (1 if m == 2 else 2 * I * A)
    assert sp.cancel(corr - expected) == 0
    amp = 2 * sp.pi * (-6) * sp.sqrt(5) / (8 * sp.sqrt(sp.pi)) * (-sp.Rational(2, 15))
    assert sp.cancel(2 * amp**2 / (4 * sp.pi) * sp.Rational(5, 32)) == sp.Rational(
        1, 64
    )


def average(even, odd):
    # Use R=sqrt(1-e^2) so all integrals are Laurent polynomials.
    # Integration by parts of (e sin chi) u^(k-1) gives this recurrence.
    R = sp.Symbol("R")
    moments = {-2: R**-3, -1: R**-1, 0: sp.S.One}
    for k in range(1, 17):
        moments[k] = sp.expand(
            ((2 * k - 1) * moments[k - 1] - (k - 1) * s * moments[k - 2]) / k
        )

    def integral(f, power=0):
        p = sp.Poly(f, u)
        return sp.expand(
            sum(c * moments[j - power] for (j,), c in p.terms()).subs(s, R**2)
        )

    # W(A^2-2vAH)=(1-(s+2u)*(A^2-2vAH))^(-1/2).
    # W and W1 are the v^0 and vH coefficients.
    W = sum(
        sp.Rational(comb(2 * k, k), 4**k) * A ** (2 * k) * (s + 2 * u) ** k
        for k in range(6)
    )
    W1 = -sp.diff(W, A)
    assert not (odd.has(H) or sp.cancel(even / H).has(H))
    n0 = integral(W * sp.cancel(even / H))
    n1 = integral(W * odd + W1 * H * even).subs(H**2, h2.subs(s, R**2))
    d0 = sp.expand(R**3 * integral(W, 2))
    d1 = sp.expand(R**3 * integral(W1, 2))
    assert d0.subs(A, 0) == 1

    # Only need [A^9] (n1*d0-H^2*n0*d1)/d0^2.
    def truncate(f):
        return sum(y * A**j for (j,), y in sp.Poly(f, A).terms() if j <= 9)

    residual = truncate(n1 * d0 - h2.subs(s, R**2) * n0 * d1)
    q = truncate(d0**2)
    for k in (1, 3, 5, 7):
        residual = truncate(residual - residual.coeff(A, k) * A**k * q)
    result = sp.Poly(sp.expand(residual).coeff(A, 9), R)
    assert not result.nth(1)
    P = sum(y * (1 - X) ** (j // 2) for (j,), y in result.terms() if j % 2 == 0)
    Q = sum(y * (1 - X) ** ((j - 3) // 2) for (j,), y in result.terms() if j % 2)
    return sp.expand(P), sp.expand(Q)


def validate(P, Q):
    # The target coefficients from B9 and the draft enter only here.
    # Castillo et al., Eq. (B9) with its outer minus sign.
    control = (
        "0 -69405/16 -1461117/256 -705875/1536 1783217/4096 304479/2048 "
        "2693335/49152 1882187/65536 9331969/524288 37778015/3145728 4497015/524288"
    )
    seq = sp.series(P + (1 - X) ** sp.Rational(3, 2) * Q, X, 0, 18).removeO().expand()
    assert [seq.coeff(X, k) for k in range(11)] == list(
        map(sp.Rational, control.split())
    )
    print("PASS signed Eq. (B9) through e^20")
    expected_p = (
        "-45115/48 -162765/32 -887113/256 -83933/192 569857/4096 134193/4096 -15/1024"
    )
    expected_q = "45115/48 34535/16 82303/128 37851/512 18573/2048"
    for poly, ctrl in ((P, expected_p), (Q, expected_q)):
        assert sp.Poly(poly, X).all_coeffs()[::-1] == list(
            map(sp.Rational, ctrl.split())
        )
    print("PASS both proposed polynomials identically")
    for k in range(11, 18):
        print(f"e^{2 * k}   {seq.coeff(X, k)}")


if __name__ == "__main__":
    verify_geodesic()
    verify_source(1)
    verify_source(2)
    print(
        "PASS geodesic, angular equation, final ST source operators, moment reduction and normalization"
    )
    even1, odd1 = radial(1)
    even2, odd2 = radial(2)
    P, Q = average(even1 + even2, odd1 + odd2)
    print("P =", P)
    print("Q =", Q)
    validate(P, Q)
