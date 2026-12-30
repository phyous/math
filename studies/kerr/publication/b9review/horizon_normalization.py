"""Check the projected quadrupole from the ST horizon sum and its incident amplitude.

At this step the fixed-spin filtration and regulator are assumed.  The calculation
never forms either radial Coulomb-wave numerator. ST means gr-qc/0306120.
"""

import sympy as sp

L, t, x, b, X, r, a, m, omega = sp.symbols("L t x b X r a m omega")
I = sp.I


def zero(value):
    assert sp.cancel(value) == 0, sp.factor(value)


def verify():
    # ST (105)-(106) after d^0 projection and nu=L+O(b^2).
    # These are the coefficients of i*b in f_{+1}, f_{-1}.
    u = L + 1
    fplus = -(-2 * (u + 2) ** 2 * (u + t) / (u * (2 * u - 1))) / (
        u * (u + 1) - L * (L + 1)
    )
    u = L - 1
    fminus = -(2 * (u - 1) ** 2 * (u + 1 - t) / ((u + 1) * (2 * u + 3))) / (
        u * (u + 1) - L * (L + 1)
    )
    # ST (144)-(146), matching index 0. Write out the gamma quotients
    # by applying Gamma(z+1)=z Gamma(z) before taking L=2.
    C11 = (
        (2 * L + 2)
        * (2 * L + 1)
        / ((L + 1 + t) * (L + 3))
        * (t - L - 1)
        * (1 - L)
        / (-2 * L - 2)
        * fplus
    )
    Dm11 = (
        -(2 * L + 1)
        * (2 * L)
        / (L + 2)
        * (L + 2)
        / (L - 2)
        * (L + 2)
        / (2 * L)
        * fminus
    )

    def limit(expr):
        return sp.cancel(expr).subs(L, 2)

    zero(limit(fminus))
    zero(limit(Dm11))
    zero(limit(fplus) - 5 * (3 + t) / 9)
    zero(limit(C11) + 5 * (3 - t) / 9)

    # ST (97),(101)-(102), after Euler transformation of the Gauss
    # functions. n=0 and n=1 give polynomials of degrees zero and one.
    def gauss(n):
        return sum(
            sp.rf(-n, j) * sp.rf(n + 5, j) * x**j / (sp.rf(3 + t, j) * sp.factorial(j))
            for j in range(n + 1)
        )

    horizon = 2 * x + limit(fplus) * gauss(1)
    zero(gauss(0) - 1)
    zero(horizon - (5 * (3 + t) / 9 - 4 * x / 3))
    # K_nu and A_+^nu each include the indicated relative i*b correction.
    K = 2 + limit(C11 - Dm11)
    Aplus = limit(fplus + fminus)
    # Translation exp(-i omega r_-) = exp(i b) when d=0.
    correction = sp.cancel(1 + horizon - K - Aplus)
    zero(
        (I * b * correction).subs(x, (1 - X / b) / 2)
        - (2 * I * X / 3 - 5 * I * b * t / 9)
    )
    K0 = sp.gamma(5) * sp.gamma(6) / (4 * sp.gamma(5) ** 2)  # (2b)^4 K_nu
    A0 = I * sp.gamma(5) / (8 * sp.gamma(1))
    zero(1 / (2 * I * K0 * A0) + sp.Rational(2, 15))
    print("PASS ST horizon, incident prefactor -2/15, relative shift 2iX/3 - 5ibt/9")
    # ODE residual on the projected sheet at fixed m. Use a logarithmic
    # derivative so no square-root branch needs to be chosen symbolically.
    D = r * r + a * a
    K = D * omega - m * a
    y = (4 * r + I * m * a) / D + 2 * I * omega / 3
    residual = (
        D * (sp.diff(y, r) + y * y)
        - 2 * r * y
        + (K * K + 4 * I * r * K) / D
        - 8 * I * omega * r
        - 4
        + 10 * m * a * omega / 3
    )
    zero(residual.subs(omega, 0))
    zero(sp.diff(residual, omega).subs(omega, 0))
    print("PASS radial equation at both retained orders")


if __name__ == "__main__":
    verify()
