"""Exact checks on the m+n=0 harmonics. Python and SymPy 1.14.

From this directory: uv run --no-project --with sympy==1.14.0 python check.py
No external tables or files are read. The analytic estimates are in README.md.
"""

from fractions import Fraction as Q
from math import factorial

import sympy as sp

if not __debug__:
    raise RuntimeError("Run with Python assertions enabled")


def zero(*exprs):
    for expr in exprs:
        simplified = sp.cancel(expr)
        assert simplified == 0, simplified


def geodesic():
    """Use the exact Carter polynomial after z=qv, x=v², J=v Lz/M, H=J-zE."""
    x, u, s, z, H, J = sp.symbols("x u s z H J")
    E2 = 1 - s * x + s**2 * x**2 * H**2
    J2 = 1 + (4 - s) * x * H**2 - z**2 * (1 - E2)
    radial = (E2 - 1) / x + 2 * u - (J2 + z**2 * (1 - E2)) * u**2 + 2 * x * H**2 * u**3
    zero(radial - (2 * u - u**2 - s) * (1 - x * H**2 * (s + 2 * u)))
    azimuth = (J - 2 * x * H * u) / (
        (1 - 2 * x * u + z**2 * x * u**2) * sp.sqrt(1 - x * H**2 * (s + 2 * u))
    )
    # d(J²)/dx, d(phi')/dx at x=0. H=1-z+O(x) appears only multiplied by x.
    phi2 = sp.diff(azimuth.subs(J, sp.sqrt(J2)), x).subs({x: 0, H: 1 - z})
    poly = sp.Poly(phi2, u)
    assert poly.degree() == 2
    advance = sum(a * b for a, b in zip(poly.all_coeffs(), [(3 - s) / 2, 1, 1]))
    zero(advance - (3 - 4 * z + 3 * z**2 / 2))
    print("Mean advance at order v² with z=qv:", sp.factor(advance))


def newtonian_moment():
    """Time weight d(mean anomaly)/dU and scaled complex position in E anomaly U."""
    h, e, s = sp.symbols("h e s")
    c, t = (h + h**-1) / 2, (h - h**-1) / (2 * sp.I)
    Y = (c - e - sp.I * sp.sqrt(s) * t) / s
    # Constant Fourier coefficient is the mean in U.
    mean = sp.expand((1 - e * c) * Y**2).coeff(h, 0)
    zero((s**2 * mean - 5 * e**2 / 2).subs(s, 1 - e**2))
    print("Time mean of conjugate position squared: 5 e²/(2 s²)")


def mst_log():
    """n=0 MST equation via the n=±1 neighbours through epsilon² at ell=2."""
    m, q = sp.symbols("m q")
    kappa = sp.sqrt(1 - q**2)
    tau0 = -m * q / kappa

    def alpha(n):
        j = n + 2
        return (
            sp.I
            * kappa
            * (j - 1) ** 2
            * (j + 1 + sp.I * tau0)
            / ((j + 1) * (2 * j + 3))
        )

    def gamma(n):
        j = n + 2
        return -sp.I * kappa * (j + 2) ** 2 * (j - sp.I * tau0) / (j * (2 * j - 1))

    def spheroid(j):
        return 2 * (j**2 - m**2) * (j**2 - 4) ** 2 / ((2 * j - 1) * j**3 * (2 * j + 1))

    lam1, lam2 = -2 * m * (1 + sp.Rational(4, 6)), spheroid(3) - spheroid(2)
    zero(-q * lam1 / 2 - m * q * (1 + sp.Rational(4, 6)))
    beta2 = 2 + sp.Rational(4, 6) - q**2 * lam2 / 4
    neighbours = alpha(0) * gamma(1) / 6 + gamma(0) * alpha(-1) / (-4)
    nu2 = sp.simplify((neighbours - beta2) / 5)
    zero(nu2 + sp.Rational(107, 210))
    flux_log = 8 * nu2  # epsilon=2M omega, and two amplitudes
    zero(4 * flux_log + sp.Rational(1712, 105))  # circular m=2 log(v) check
    print("nu2 =", nu2, "  flux log coefficient in (M omega)² =", flux_log)
    return Q(int(flux_log.p), int(flux_log.q))


def radial_ode():
    """Independent quadrupole log from the Teukolsky equation at large radius."""
    r, m, q, x = sp.symbols("r m q x")
    t = sp.I * m * q
    lam2 = sp.Rational(50, 945) * (9 - m**2)
    # Project the second-order angular perturbation onto the spherical state.
    # First-order eigenfunction correction is (2/3)(x-m/3) S0.
    for mm, density in [(1, (1 + x) ** 2 * (1 - x**2)), (2, (1 + x) ** 4)]:
        perturb = 1 - x**2 - sp.Rational(8, 3) * x * (x - sp.Rational(mm, 3))
        zero(sp.integrate((perturb - lam2.subs(m, mm)) * density, (x, -1, 1)))

    delta = r**2 - 2 * r + q**2

    def op(h):
        return delta * sp.diff(h, r) + (6 * (r - 1) + 2 * t) * h

    a, b, c = sp.symbols("a b c")
    f = a + b / r + c / r**2
    err1 = sp.expand(op(f) - 10 * r - sp.Rational(10, 3) * t)
    f_coeff = sp.solve([err1.coeff(r, k) for k in (1, 0, -1)], (a, b, c))
    f = f.subs(f_coeff)
    zero(f - sp.Rational(5, 3) - 2 / r - (2 - t) / r**2)
    g = a * r + b + c / r
    err2 = sp.expand(op(g) - 2 * (r**2 + q**2) * f + delta * f**2 + lam2 * q**2)
    g_coeff = sp.solve([err2.coeff(r, k) for k in (2, 1, 0)], (a, b, c))
    zero(
        g_coeff[a] - sp.Rational(5, 63), g_coeff[b] - sp.Rational(37, 63) + 5 * t / 189
    )
    coeff = -2 * g_coeff[c]
    print("Separate radial ODE: squared kernel log coefficient =", coeff)
    return Q(int(coeff.p), int(coeff.q))


def log_polynomial(power, limit):
    """Return ordinary coefficients via P(log P)'=P', then multiply by P^power."""
    a, b = Q(-4, 3), Q(1, 2)
    derivatives = [Q(0), a, 2 * b - a * a]
    for k in range(3, limit + 1):
        derivatives.append(-a * derivatives[k - 1] - b * derivatives[k - 2])
    result = [Q(0)] + [derivatives[k] / k for k in range(1, limit + 1)]
    for _ in range(power):
        for k in range(limit, 0, -1):
            result[k] += a * result[k - 1] + (b * result[k - 2] if k >= 2 else 0)
    return result


def finite_sum(N, k):
    """Independent derivative of the finite binomial sum in the note."""
    assert k > 2 * N
    terms = [
        Q(-9, 32) ** j
        * Q(factorial(k - N - j - 1), factorial(j) * factorial(k - 2 * j))
        for j in range(k // 2 + 1)
    ]
    # Last term has strictly lowest 2-adic valuation.
    for term in terms[:-1]:
        relative = term / terms[-1]
        assert relative.numerator % 2 == 0 and relative.denominator % 2 != 0
    return Q(4, 3) ** k * (-1) ** (N + 1) * factorial(N) * sum(terms)


def flux_coefficients(log_coeff, limit=120):
    # These six constants are regression targets, not inputs to either method.
    expected = {
        7: [
            Q(1415879746037, 84833493174144),
            Q(31902379453963, 9501351235504128),
            Q(117396186233749, 149646281959190016),
        ],
        8: [
            Q(393807779245, 28213854064704),
            Q(377382794278093, 149646281959190016),
            Q(1366940755301777, 2581398363796027776),
        ],
    }
    for power, name in [(7, "angular"), (8, "energy")]:
        m_weight = 2 if power == 7 else 1
        onset = 2 * power + 6
        prefactor = log_coeff * Q(m_weight, 64) * Q(5, 2) ** 2 * 6**power
        s_power = Q(3 * power - 3, 2) - 4
        assert prefactor == -Q(1560060, 7) * (3 if power == 8 else 1)
        assert s_power == (5 if power == 7 else Q(13, 2))
        coeffs = log_polynomial(power, limit)
        for k in range(2 * power + 1, limit + 1):
            assert coeffs[k] == finite_sum(power, k) != 0, (power, k)
        print(f"{name} multiplicative factor e^4 s^({s_power})")
        for k, value in enumerate(expected[power], onset - 1):
            answer = prefactor * coeffs[k]
            assert value == answer
            print(f"  q^{k} v^{k + onset}: {answer}")
    print(f"PASS independent exact formulas for 2N < k <= {limit}, N=7,8")


if __name__ == "__main__":
    geodesic()
    newtonian_moment()
    log_coeff = mst_log()
    assert radial_ode() == log_coeff
    flux_coefficients(log_coeff)
