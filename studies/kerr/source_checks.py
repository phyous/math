"""Exact spin -2 quadrupole source through O(v), A=q*v**2 held fixed.

Run with SymPy 1.14. No coefficients from eccentric flux tables enter.
r,A,M denote lengths in any common unit until effective_source, where pM=1.
"""

import sympy as s

I = s.I
r, A, M, m, u, L, w, t, z, x = s.symbols("r A M m u L w t z x", real=True)
D = r**2 + A**2
Delta = D - 2 * M * r
c = A * w
lam = 4 - 10 * m * c / 3
K = D * w - m * A


def zero(*args):
    for expr in args:
        check = s.simplify(s.factor(expr))
        assert check == 0, check


def radial():
    # Factor Y = Delta^2 exp(-i int K/Delta dr), equation for R/Y.
    y = (4 * (r - M) - I * K) / Delta
    zero(
        2 * Delta * y - 2 * (r - M) - (6 * (r - M) - 2 * I * K),
        Delta * (s.diff(y, r) + y**2)
        - 2 * (r - M) * y
        + (K**2 + 4 * I * (r - M) * K) / Delta
        - 8 * I * w * r
        - lam
        - (4 - lam - 10 * I * r * w),
    )
    # At M=0, h = 1 + w*(5ir/3+C) gives no residual through linear order.
    zero((6 * r + 2 * I * m * A) * 5 * I / 3 + 10 * m * A / 3 - 10 * I * r)
    # The horizon-regular integral for the order-w remainder.
    # y=(r-r_plus)/(r-r_minus), d=r_plus-r_minus and alpha=2imA/d.
    y, d, alpha = s.symbols("y d alpha", positive=True)
    J = s.Function("J")(y)
    rem = 10 * I * M / d * (1 - y) ** 6 * y ** (-3 - alpha) * J
    rem_y = s.diff(rem, y).subs(J.diff(y), y ** (2 + alpha) / (1 - y) ** 6)
    zero(d * y * rem_y + (3 * d * (1 + y) / (1 - y) + alpha * d) * rem - 10 * I * M)
    # Wave-zone operator L = z^2 d^2 - 2 z d + z^2 -4iz -4.
    # Check derivative correction and incoming normalization directly.
    # Use integral 1F1(5;6;2iz) = 5 int_0^1 h^4 exp(2izh) dh.
    a = 2 * I * z
    endpoint = lambda h: sum(
        (-1) ** j * s.factorial(4) / s.factorial(4 - j) * h ** (4 - j) / a ** (j + 1)
        for j in range(5)
    )
    incoming = -5 * z**4 * endpoint(0)
    outgoing = 5 * z**4 * endpoint(1)
    zero(incoming - 15 * I / (4 * z))
    for f, sign in [(incoming, -1), (outgoing, 1)]:
        # Remove exp(sign*i*z) before differentiation.
        deriv = lambda f: s.diff(f, z) + sign * I * f
        op = lambda f: (
            z**2 * deriv(deriv(f)) - 2 * z * deriv(f) + (z**2 - 4 * I * z - 4) * f
        )
        g = -I / 3 * (deriv(f) - f / z) + f / 3
        zero(op(f), op(g) + (s.Rational(4, 3) - 4 * I / z) * f)
        if sign == -1:
            zero(s.limit(z * g, z, s.oo))
    F = incoming * s.exp(-I * z) + outgoing * s.exp(I * z)
    zero(s.series(F, z, 0, 6).removeO() - z**4 * (1 + 2 * I * z / 3))
    # R1/R0 = -i/3 (3/z + 2i/3) + 1/3 through the constant term.
    zero(-I / 3 * (3 / z + 2 * I / 3) + s.Rational(1, 3) - (-I / z + s.Rational(5, 9)))
    # Direct local radial equation for R through linear order.
    d = (4 * r + I * m * A) / D + 2 * I * w / 3
    eq = (
        D * (s.diff(d, r) + d**2)
        - 2 * r * d
        + (K**2 + 4 * I * r * K) / D
        - 8 * I * w * r
        - lam
    )
    zero(eq.subs(w, 0), eq.diff(w).subs(w, 0))
    print("Radial equation, incoming wave, and matching verified.")


def angular():
    # S0 below is divided by its value at the equator.
    for mm, S0, ratio in [(1, (1 + x) * s.sqrt(1 - x * x), 2), (2, (1 + x) ** 2, 1)]:
        c0 = s.sqrt(5) / (8 * s.sqrt(s.pi)) * ratio
        J = 2 * s.pi * c0**2 * S0**2
        zero(
            s.integrate(J, (x, -1, 1)) - 1,
            s.integrate(x * J, (x, -1, 1)) - s.Rational(mm, 3),
        )
        S = S0 * (1 + 2 * c / 3 * (x - s.Rational(mm, 3)))
        eq = (
            s.diff((1 - x**2) * s.diff(S, x), x)
            + (
                -(c**2) * (1 - x**2)
                - (m - 2 * x) ** 2 / (1 - x**2)
                + 4 * c * x
                - 2
                + 2 * m * c
                + lam
            )
            * S
        )
        eq = eq.subs(m, mm)
        zero(eq.subs(w, 0), eq.diff(w).subs(w, 0))
        one = s.sqrt(1 - x**2)
        adj = lambda S, j: -one * s.diff(S, x) + (-mm / one + c * one + j * x / one) * S
        H = adj(S, 2)
        G = adj(H, 1)
        e1 = (H - (-2 * mm + c / 3) * S).subs(x, 0)
        e2 = (G - (4 * mm**2 - 4 - 4 * mm * c / 3) * S).subs(x, 0)
        for err in (e1, e2):
            zero(err.subs(w, 0), err.diff(w).subs(w, 0))
    print("Angular equation, normalization, and L1,L2 identities verified.")


def projections():
    # Check reduction of the Sasaki-Tagoshi B2 operators by formal adjoints.
    R = s.Function("R")(r)
    S = s.Function("S")(x)
    rho = 1 / (r - I * A * x)
    rb = 1 / (r + I * A * x)
    one = s.sqrt(1 - x * x)
    ad = lambda f, j: -one * s.diff(f, x) + (-m / one + c * one + j * x / one) * f
    rr = lambda f: s.diff(f, r) - I * K / Delta * f
    eq = lambda f: f.subs(x, 0)
    H = eq(ad(S, 2)) / eq(S)
    G = eq(ad(ad(S, 2), 1)) / eq(S)
    nn = -2 * r**3 / Delta**2 * ad(rho ** (-4) * ad(rho**3 * S * R, 2), 1)
    mn = (
        -s.sqrt(2)
        * r**4
        / Delta
        * (
            rr(rho ** (-4) * rb**2 * ad(rho**3 * S * R, 2))
            + ad(rho ** (-4) * rb**2 * rr(rho**3 * S * R), 2)
        )
    )
    bb = -r * rr(rho ** (-4) * rr(rho**3 * S * R))
    zero(
        eq(nn) / eq(S) + 2 * r**4 / Delta**2 * R * (G - 2 * I * A / r * H),
        eq(mn) / eq(S) + 2 * s.sqrt(2) * r**3 / Delta * H * (rr(R) - 2 * R / r),
        eq(bb) / eq(S) + r**2 * (rr(rr(R)) - 2 * rr(R) / r),
    )
    print("All four formal adjoint source terms verified.")


def effective_source():
    # Physical frequency v*w, physical radial speed v*u and specific
    # angular momentum v*L expressed in units p*M=1. Use t as v.
    P = D + t * (r * r * u - A * L)
    B = A - t * L
    H = -2 * m + A * t * w / 3
    G = 4 * m * m - 4 - 4 * m * A * t * w / 3
    j = (4 * r + 2 * I * A * m) / D - I * t * w / 3  # (d_r - iK/D) R / R
    # Remaining radial and angular multiplicative corrections to D^2 W S0.
    F = 1 + 2 * I * r * t * w / 3 + m * A * t * w / 3
    nn = -(P**2) / D**2 * (G - 2 * I * A / r * H)
    mn = 2 * I * B * P / D * H * (j - 2 / r)
    bb = B**2 * (s.diff(j, r) + j**2 - 2 * j / r)
    raw = (nn + mn + bb) * D**2 * F / (2 * r * r)
    for mm in (2, 1):
        # F before the phase exp(-im phi) and with overall 22 normalization.
        W = D ** s.Rational(mm, 2) / (r + I * A) ** mm
        Sratio = 1 if mm == 2 else 2
        J = raw.subs(m, mm)
        f0, fu, fl, fw = [
            s.factor(-Sratio * W / 6 * h.subs(t, 0))
            for h in (J, J.diff(t, u), J.diff(t, L), J.diff(t, w))
        ]
        print(
            "m=",
            mm,
            "coefficients (1, v*u, v*L, v*w) =",
            tuple(map(s.simplify, (f0, fu, fl, fw))),
        )
        # w -> i d/dT, phase differentiated as well.
        f1 = (fu + I * s.diff(fw, r)) * u + (fl + mm * fw / D) * L
        if mm == 2:
            zero(f0 - D, f1)
        else:
            X = s.sqrt(D)
            Xprime = (r * u - I * L) / X
            zero(f0 - 2 * I * A * X, f1 - (2 * A**2 * Xprime / 3 - 4 * I * L * X / 3))
    print("Both effective sources verified after integration by parts.")


def normalization():
    # Unit of length arbitrary. Drop mu and a common omega^4.
    amp = 2 * s.pi * (-6) * s.sqrt(5) / (8 * s.sqrt(s.pi)) / (-s.Rational(15, 2))
    zero(amp - s.sqrt(s.pi / 5), 2 * amp**2 / (4 * s.pi) * 2 * 2**5 - s.Rational(32, 5))
    # Circular orbit at scaled r=1, orbital frequency 1/(1+v A).
    flux = (1 - 5 * t * A) * (
        (1 + A * A) ** 2 + (1 + A * A) * (2 * A - t * (4 + 6 * A**2) / 3) ** 2 / 64
    )
    flux = s.expand(flux.subs(t, 0) + t * flux.diff(t).subs(t, 0))
    zero(
        flux
        - 1
        - 33 * A**2 / 16
        - 17 * A**4 / 16
        + t * (61 * A / 12 + 505 * A**3 / 48 + 87 * A**5 / 16)
    )
    print("Normalization and circular limit verified.")


if __name__ == "__main__":
    radial()
    angular()
    projections()
    effective_source()
    normalization()
