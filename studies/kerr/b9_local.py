"""Independent, no-fit derivation conditional on the leading-spin model in b9_local.md.

Run with Python 3 and SymPy 1.14.0. The symbolic calculation consumes no
flux data. Only the final regression tests refer to Castillo et al. (2026).
"""

import sympy as s

u, A, v, P, L, T, Q, D, h, w, x = s.symbols("u A v P L T Q D h w x", real=True)
rat = s.Rational
ii = s.I
MAX_SPIN = 10
H2 = 1 + (4 - 2 * D) * A**2 + D**2 * A**4
H1 = -A * (4 - D + D**2 * A**2)


def reduce_root(expr, root, square):
    """Reduce powers modulo root**2 = square."""
    return sum(
        c * root ** (j % 2) * square ** (j // 2)
        for (j,), c in s.Poly(expr.expand(), root).terms()
    ).expand()


def local_flux():
    # Z is the scaled complex equatorial position. Here V = Z'/Z.
    # Acceleration Z'' = f Z + g Z', modulo v**2 at fixed A.
    V = (P + ii * L) / T
    f, fp = -(u**3), 3 * u**5 * P
    g, gp = 2 * ii * v * A * f, 2 * ii * v * A * fp
    fpp0 = -15 * u**7 * P**2 + 3 * u**5 * (Q + f * T)
    Z2 = f + g * V  # Z''/Z
    Z3 = fp + g * f + (f + gp) * V  # Z'''/Z
    Z4 = fpp0 + f * f + 2 * fp * V  # Z''''/Z at v = 0

    # Derivatives of mass quadrupole divided by Z**2 and current by Z.
    M2 = 2 * (V**2 + Z2)
    M3 = 2 * (3 * V * Z2 + Z3)
    J2 = (-3 * A / 2 + v * L) * Z2 - ii * v * A**2 * Z3 / 2
    J3 = (-3 * A / 2 + v * L) * Z3 - ii * v * A**2 * Z4 / 2
    mass = T**2 * s.im(s.conjugate(M2) * M3) / 5
    current = 8 * T * s.im(s.conjugate(J2) * J3) / 45
    full = (rat(5, 32) * (mass + current)).expand()
    result = reduce_root(full.coeff(v, 0) + v * full.coeff(v, 1), P, T * Q - L**2)
    assert not result.has(P)
    # Substitute the two turning-point conditions. L is the kinematic
    # angular momentum, H = h + v H1 the canonical angular momentum.
    result = result.subs(
        {
            T: u**-2 + A**2,
            L: h + v * (H1 + 2 * A * u),
            Q: 2 * u - D + D**2 * (A**2 - 2 * v * A * h),
        }
    ).expand()
    return [reduce_root(result.coeff(v, j), h, H2) for j in (0, 1)]


def average(poly):
    """Uniform anomaly average of poly(u)/u**2, u = 1 + e cos(chi)."""
    out = 0
    for (j,), c in s.Poly(poly, u).terms():
        if j == 0:
            out += c / w**3
        elif j == 1:
            out += c / w
        else:
            m = j - 2
            out += c * sum(
                s.binomial(m, 2 * k) * s.binomial(2 * k, k) * (1 - D) ** k / 4**k
                for k in range(m // 2 + 1)
            )
    return out.expand()


def truncate(poly):
    expanded = poly.expand()
    return sum(expanded.coeff(A, k) * A**k for k in range(MAX_SPIN + 1))


def divide(top, bottom, parity):
    """Series division over the quadratic field with w**2 = D."""
    top = reduce_root(top, h, H2)
    bottom = reduce_root(bottom, w, D)
    assert bottom.coeff(A, 0) == 1
    result = {}
    for j in range(parity, MAX_SPIN + 1, 2):
        residual = top.coeff(A, j) - sum(
            c * bottom.coeff(A, j - k) for k, c in result.items()
        )
        result[j] = reduce_root(residual, w, D)
    return result


def derive():
    F0, F1 = local_flux()
    # dT/dchi = (W0 + v W1)/u**2. Expand in A, keeping eccentricity exact.
    C = D + 2 * u
    W0 = sum(s.binomial(-s.S.Half, j) * (-(A**2) * C) ** j for j in range(MAX_SPIN // 2 + 1))
    W1 = (
        -A
        * h
        * C
        * sum(
            s.binomial(rat(-3, 2), j) * (-(A**2) * C) ** j for j in range((MAX_SPIN + 1) // 2)
        )
    )
    d0, d1 = [(average(W) * w**3).expand() for W in [W0, W1]]
    a0 = average(truncate(W0 * F0))
    a1 = average(truncate(W1 * F0 + W0 * F1))
    odd = divide(a1 * d0 - a0 * d1, d0**2, 1)
    # For even orders the remaining factor h = sqrt(H2) must be expanded.
    root_series = sum(
        s.binomial(s.S.Half, j) * (H2 - 1) ** j for j in range(MAX_SPIN // 2 + 1)
    )
    even = divide(a0.coeff(h, 1) * root_series, d0, 0)
    coefficients = {}
    for k, value in sorted({**even, **odd}.items()):
        value = value.subs(D, 1 - x).expand()
        poly = value.coeff(w, 0)
        radical = s.cancel(value.coeff(w, 1) / (1 - x))
        assert poly.is_polynomial(x) and radical.is_polynomial(x)
        coefficients[k] = (poly, radical)
    return coefficients


def check(got):
    # Castillo, Munna, Nasipak, Brown & Evans, arXiv:2611.30437,
    # Appendix B, plus the normalization C0. P and Q listed low to high.
    controls = {
        0: ("1 7/8", "0"),
        1: ("-61/12 -119/8 -183/32", "0"),
        2: ("33/16 95/16 311/128", "0"),
        3: ("-793/48 -1165/16 -7345/128 -1031/64", "6 21/4"),
        4: ("41/16 91/8 1029/128 143/64", "-3/2 -21/16"),
        5: ("-887/16 -3479/12 -71851/384 -5785/96 -15439/1024", "50 1299/16 657/32"),
        6: ("227/32 2361/64 4475/256 1743/512 87/128", "-227/32 -349/32 -597/256"),
        7: (
            "-22403/96 -80399/64 -202743/256 -192223/1536 -7779/2048 -2407/512",
            "22403/96 14557/32 39651/256 1557/64",
        ),
        8: ("735/32 3755/32 14537/256 375/256 -63/32", "-735/32 -2651/64 -2377/256 -261/256"),
        10: (
            "9385/128 12231/32 56481/256 3417/512 -198827/16384 -783/512",
            "-9385/128 -41363/256 -29991/1024 -55/2048",
        ),
    }

    def parse(string):
        return sum(rat(n) * x**j for j, n in enumerate(string.split()))

    for j, (p, q) in controls.items():
        assert got[j] == (parse(p), parse(q)), (j, got[j])
    published = parse(
        "0 -69405/16 -1461117/256 -705875/1536 1783217/4096 304479/2048 "
        "2693335/49152 1882187/65536 9331969/524288 37778015/3145728 4497015/524288"
    )
    p, q = got[9]
    closed = p + (1 - x) ** rat(3, 2) * q
    expansion = s.series(closed, x, 0, 14).removeO().expand()
    assert s.series(expansion, x, 0, 11).removeO() == published
    print("PASS C0, B1-B8, B10 as exact functions and B9 through e^20")
    print("B9 divided by q^9, x=e^2, convention P+(1-x)^(3/2)Q")
    print("P =", p)
    print("Q =", q)
    print("At e=1/2:", s.N(closed.subs(x, rat(1, 4)), 25))
    for k in [11, 12, 13]:
        print(f"Predicted e^{2 * k}:", expansion.coeff(x, k))


if __name__ == "__main__":
    check(derive())
