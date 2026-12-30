"""A candidate for Castillo et al. (arXiv:2611.30437), App. B, Eq. (B9).

Exact for the stated leading-spin quadrupole model. Not a Teukolsky calculation.
Run with Python and SymPy 1.14, e.g. uv run --with sympy==1.14.0 kerr.py.
Only the final tests and reference data refer to the published flux coefficients.
"""

from math import comb
from sympy.polys.rings import ring
from sympy.polys.domains import QQ as Q

R, u, x, b, v, w, I, T = ring("u,x,b,v,w,I,T", Q)
# x=e^2, u=1+e cos(chi), w=e sin(chi), T=(1-x)^1.5.
# b=q/p, v=p^(-1/2) treated as independent formal markers. Keep v^0,v^1.
s = 1 - x
N = 10


def reduce(poly):
    """Truncate and impose w^2 = 2u-u^2-s, I^2=-1, T^2=s^3."""
    groups = {}
    for (a, c, d, h, j, k, l), val in poly.items():
        if d > N or h > 1:
            continue
        key = (a, c, d, h, j % 2, k % 2, l % 2)
        group = groups.setdefault((j // 2, l // 2), {})
        group[key] = group.get(key, Q.zero) + (-val if (k // 2) % 2 else val)
    return sum(
        (
            R.from_dict(g) * (2 * u - u**2 - s) ** j * s ** (3 * l)
            for (j, l), g in groups.items()
        ),
        R.zero,
    )


def power(z, alpha):
    """Expand (1+z)^alpha through the relevant powers of b."""
    result = term = R.one
    for n in range(1, N + 1):
        term = reduce(term * z) * ((alpha + 1 - n) / n)
        if not term:
            break
        result += term
    return result


def avg_u(n):
    """Uniform anomaly average of u^n for n >= 0."""
    assert n >= 0
    return sum(
        (Q(comb(n, 2 * k) * comb(2 * k, k), 4**k) * x**k for k in range(n // 2 + 1)), R.zero
    )


def avg(f, denom, period=False):
    """Average f/u^denom, multiplying the period alone by s^(3/2)."""
    out = R.zero
    for (a, c, d, h, j, k, l), val in f.items():
        if j:
            continue  # odd sine terms integrate to zero
        assert k == l == 0
        n = a - denom
        if period:
            z = {-2: R.one, -1: s}[n] if n < 0 else T * avg_u(n)
        else:
            z = avg_u(n)  # verifies cancellation of negative powers
        out += val * x**c * b**d * v**h * z
    return out


def extract(f, n):
    return R.from_dict(
        {
            (a, c, 0, 0, j, k, l): val
            for (a, c, d, h, j, k, l), val in f.items()
            if d == n and h == n % 2
        }
    )


def calculate(energy=False):
    j0 = power((4 - 2 * s) * b**2 + s**2 * b**4, Q(1, 2))
    j = j0 + v * b * (s - 4 - s**2 * b**2)
    k = reduce(b**2 - 2 * v * b * j0)
    D = -k * (s + 2 * u)
    B = power(D, Q(1, 2))
    Bi = power(D, -Q(1, 2))
    H = 1 + b**2 * u**2
    Hhalf = power(H - 1, Q(1, 2))
    omega = reduce(u**2 * (j + 2 * v * b * u) * power(H - 1, Q(-1)))
    assert reduce(B * Bi) == 1

    def delta(Y, m, d):
        # Derivative of exp(i m phi) Y/u^d with the phase and denominator removed.
        return reduce(
            B * (u**2 * (-w * Y.diff(u) + (u - 1) * Y.diff(w)) + d * u * w * Y)
            + I * m * omega * Y
        )

    def flux(Z, m, d):
        second = delta(delta(Z, m, d), m, d)
        third = delta(second, m, d)
        if energy:
            second = third
        conjugate = R.from_dict({key: (-a if key[5] else a) for key, a in second.items()})
        cross = reduce(conjugate * third)
        if energy:
            assert not any(key[5] for key in cross)
            return avg(reduce(cross * Bi), 2 * d + 2)
        imag = R.from_dict(
            {(a, c, n, h, j, 0, l): val for (a, c, n, h, j, i, l), val in cross.items() if i}
        )
        return avg(reduce(imag * Bi), 2 * d + 2)

    mass = H
    current = reduce(
        -Q(3, 2) * b * Hhalf + v * (j0 * Hhalf - I * b**2 * delta(Hhalf, 1, 1) / 2)
    )
    numerator = (
        flux(mass, 2, 2) / 64 + flux(mass, 0, 2) / 192 if energy else flux(mass, 2, 2) / 32
    ) + flux(current, 1, 1) / 36
    period = avg(Bi, 2, True)
    normalized = reduce(numerator * power(period - 1, Q(-1)))
    assert reduce(period * normalized) == numerator
    return [extract(normalized, n) for n in range(N + 1)]


if __name__ == "__main__":
    C = calculate()
    for n, z in enumerate(C):
        print(n, z)
