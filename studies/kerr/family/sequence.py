"""Exact projected angular-momentum and energy families. No reference data inputs."""

import argparse
import json

from flint import fmpq as Q
from flint import fmpq_mpoly_ctx
from flint import fmpq_poly as Poly

ctx = fmpq_mpoly_ctx.get(("u", "Z", "Zb", "V", "Vb", "I", "A", "v", "D", "h", "P"))
u, Z, Zb, V, Vb, ii, A, v, D, h, P = ctx.gens()


def trim(expr):
    """Enforce v**2=0."""
    return ctx.from_dict({k: c for k, c in expr.to_dict().items() if k[7] < 2})


def dt(expr):
    """Differentiate on the projected orbit before fixing the turning points."""
    flow = [
        -(u**3) * (Z * Vb + Zb * V) / 2,
        V,
        Vb,
        -(u**3) * (Z + 2 * ii * v * A * V),
        -(u**3) * (Zb - 2 * ii * v * A * Vb),
    ]
    return trim(sum(d * expr.derivative(k) for k, d in enumerate(flow)))


def conj(expr):
    return ctx.from_dict(
        {
            (k[0], k[2], k[1], k[4], k[3], *k[5:]): (-1) ** k[5] * c
            for k, c in expr.to_dict().items()
        }
    )


def invariant(expr, imag):
    """Contract complex vectors, divide by u**2 and impose the orbit identities."""
    # P = u Re(conj(Z)*V)
    B = 1 + A**2 * u**2
    L = h + v * A * (D - 4 - D**2 * A**2 + 2 * u)
    speed2 = 2 * u - D + D**2 * (A**2 - 2 * v * A * h)
    P2 = trim(B * speed2 - u**2 * L**2)
    h2 = (1 - D * A**2) ** 2 + 4 * A**2
    contracted = ctx.constant(0)
    for k, c in trim(expr).to_dict().items():
        j, z, zb, w, wb, i, a, b, d, g, _ = k
        assert z + w == zb + wb
        p = j - z - zb - 2
        assert p >= 0
        contracted += (
            c
            * u**p
            * ii**i
            * A**a
            * v**b
            * D**d
            * h**g
            * B ** min(z, zb)
            * speed2 ** min(w, wb)
            * (P - ii * u * L) ** max(z - zb, 0)
            * (P + ii * u * L) ** max(zb - z, 0)
        )
    reduced = ctx.constant(0)
    for k, c in trim(contracted).to_dict().items():
        j, _, _, _, _, i, a, b, d, g, p = k
        if i % 2 == imag:
            reduced += (
                (-1) ** (i // 2)
                * c
                * u**j
                * A**a
                * v**b
                * D**d
                * h**g
                * P ** (p % 2)
                * P2 ** (p // 2)
            )
    out = ctx.constant(0)
    for k, c in trim(reduced).to_dict().items():
        j, _, _, _, _, _, a, b, d, g, p = k
        assert p == 0
        out += c * u**j * A**a * v**b * D**d * h ** (g % 2) * h2 ** (g // 2)
    return out


def local_fluxes():
    """Instantaneous normalized L and E fluxes divided by u**2."""
    angular = energy = ctx.constant(0)
    for moment, lweight, eweight in [
        (Z**2, Q(1, 32), Q(1, 64)),
        (A * Z + v * (ii * A**2 * V - 2 * h * Z) / 3, Q(1, 16), Q(1, 16)),
        (Z * Zb, Q(0), Q(1, 192)),
    ]:
        second = dt(dt(moment))
        third = dt(second)
        angular = angular + lweight * conj(second) * third
        energy = energy + eweight * conj(third) * third
    return invariant(angular, 1), invariant(energy, 0)


X = Poly([0, 1])
d = 1 - X
d3 = d**3
zero = Poly(0)
unit = Poly(1)


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def sub(a, b):
    return a[0] - b[0], a[1] - b[1]


def scale(c, a):
    return c * a[0], c * a[1]


def product(a, b, n):
    """Coefficient [t^n] of a*b, in the basis (1, D^(3/2))."""
    result = (zero, zero)
    for j in range(max(0, n + 1 - len(b)), min(n + 1, len(a))):
        p, q = a[j]
        r, s = b[n - j]
        result = add(result, (p * r + d3 * (q * s), p * s + q * r))
    return result


def divide(top, bottom):
    assert bottom[0] == (unit, zero)
    out = []
    for n, term in enumerate(top):
        out.append(sub(term, product(out, bottom, n)))
    return out


def rows(nmax, jmax):
    """Unnormalized moments and normalized period, including binomial weights."""
    c = [Q(1)]
    for n in range(nmax):
        c.append(c[-1] * Q(2 * n + 1, 2 * n + 2))
    raw = [unit, d + 2]
    for n in range(1, nmax + jmax):
        raw.append(
            ((2 * n + 1) * (d + 2) * raw[n] - n * d * (d + 8) * raw[n - 1]) / (n + 1)
        )
    # Negative rows incorporate the factor D^(3/2).
    period = []
    neg2, neg1 = (unit, zero), (d, zero)
    for n, coeff in enumerate(c):
        period.append(scale(coeff, neg2))
        neg2 = add(scale(d, neg2), scale(2, neg1))
        neg1 = add(scale(d, neg1), (zero, 2 * raw[n]))
    weighted = []
    for _ in range(jmax + 1):
        weighted.append([coeff * f for coeff, f in zip(c, raw)])
        raw = [(raw[j + 1] - d * raw[j]) / 2 for j in range(len(raw) - 1)]
    return weighted, period


def hseries(nmax):
    # 2 H(t) h' = H'(t) h.
    a, b = 4 - 2 * d, d**2
    root = [unit]
    for n in range(nmax):
        root.append(
            ((1 - 2 * n) * a * root[n] + (4 - 2 * n) * b * (root[n - 1] if n else zero))
            / (2 * n + 2)
        )
    return [(r, zero) for r in root]


def local_terms(energy, flux):
    """Split the reduced local expression into polynomial rows U and V."""
    terms = [[], []]
    for (j, _, _, _, _, _, a, b, z, g, _), c in flux.to_dict().items():
        assert g == (1 ^ energy ^ b) and a % 2 == b
        assert j <= 9 and j + 2 * z - a + b <= 3 + energy + 2 * b
        terms[b].append((a // 2, j, c * d**z))
    return terms


def compute(maxspin):
    """Return {L: [(P_0,Q_0),...], E: ...} as exact polynomials in x=e^2."""
    if maxspin < 0:
        raise ValueError("Spin cutoff must be nonnegative")
    nmax = maxspin // 2
    moments, period = rows(nmax + 1, 9)
    root = hseries(nmax)
    periodprime = [scale(n + 1, term) for n, term in enumerate(period[1:])]
    output = {}
    for energy, flux in enumerate(local_fluxes()):
        U, Vlocal = local_terms(energy, flux)

        def numerators(terms, derivative=False):
            result = []
            for n in range(nmax + 1):
                total = zero
                for k, j, c in terms:
                    if n >= k:
                        r = n - k
                        # Differentiate only W, keeping the instantaneous source fixed.
                        wt = (
                            (r + 1) * moments[j][r + 1] if derivative else moments[j][r]
                        )
                        total = total + c * wt
                result.append((total, zero))
            return result

        even = divide(numerators(U), period)
        factor = (
            [(unit, zero)] if energy else [(z, zero) for z in (unit, 4 - 2 * d, d**2)]
        )
        change = [
            sub(product(even, periodprime, n), val)
            for n, val in enumerate(numerators(U, derivative=True))
        ]
        corrected = [
            add(val, scale(2, product(factor, change, n)))
            for n, val in enumerate(numerators(Vlocal))
        ]
        odd = divide(corrected, period)
        # The outside h factor multiplies even L and odd E.
        output["E" if energy else "L"] = [
            product(root, series, k // 2) if energy == k % 2 else series[k // 2]
            for k in range(maxspin + 1)
            for series in [(even, odd)[k % 2]]
        ]
    return output


def package(families):
    return {
        "scope": "Projected quadrupole fluxes. Identification with physical PN terms requires separate matching and a soft-frequency analysis.",
        "format": "Each list is indexed by spin k. Read P(x)+(1-x)^(3/2) Q(x), x=e^2, ascending rational coefficients. Empty list is zero. L and E use the outgoing sign.",
        **{
            key: [
                {
                    name: list(map(str, poly.coeffs()))
                    for name, poly in zip(("P", "Q"), pair)
                }
                for pair in pairs
            ]
            for key, pairs in families.items()
        },
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-spin", type=int, default=20)
    args = parser.parse_args()
    print(json.dumps(package(compute(args.max_spin)), indent=2))
