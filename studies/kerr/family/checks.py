"""Finite certificates for degree bounds, source normalization and cross-checks."""

import json
import sys
from itertools import pairwise
from math import comb
from pathlib import Path

import sympy as sy

if __package__:
    from .leading import document, leading
    from .sequence import Poly, Q, X, compute, d, local_fluxes, package, zero
else:
    from leading import document, leading
    from sequence import Poly, Q, X, compute, d, local_fluxes, package, zero

HERE = Path(__file__).resolve().parent


def axisymmetric():
    """The extra quadrupole for energy, from the source in ../derivation.md."""
    r, A, u, L, w, v = sy.symbols("r A u L w v", real=True)
    i = sy.I
    g = r**2 + A**2
    # m=0, S/S_* = sqrt(6) at the equator.
    j = 4 * r / g - i * v * w / 3
    P = g + v * (r**2 * u - A * L)
    B = A - v * L
    H = A * v * w / 3
    raw = (
        -sy.sqrt(6)
        * g**2
        * (1 + 2 * i * r * v * w / 3)
        / (12 * r**2)
        * (
            P**2 / g**2 * (4 + 2 * i * A * H / r)
            + 2 * i * B * P * H / g * (j - 2 / r)
            + B**2 * (j.diff(r) + j**2 - 2 * j / r)
        )
    )
    f0 = sy.factor(raw.subs(v, 0))
    f1 = sy.factor(raw.diff(v).subs(v, 0))
    after = f1.subs(w, 0) + i * u * f1.diff(w, r)
    assert sy.simplify(f0 + sy.sqrt(6) * (g + 2 * A**2) / 3) == 0
    assert sy.simplify(after - 4 * sy.sqrt(6) * A * L / 3) == 0
    assert sy.Rational(2, 3) / 128 == sy.Rational(1, 192)
    print("PASS m=0 effective source and energy weight")


def local_bounds():
    """For f(s,y,z) check ord_(1-y) >= p-r and growth <= q+r at s^r."""
    for e, flux in enumerate(local_fluxes()):
        for b in (0, 1):
            p, q = [[(1, 0), (2, 2)], [(1, 3), (0, 2)]][e][b]
            grouped = {}
            for (j, _, _, _, _, _, a, parity, w, g, _), c in flux.to_dict().items():
                if parity != b:
                    continue
                assert a % 2 == b and g == (1 ^ e ^ b)
                k = a // 2
                r = 3 + e + 2 * b + 2 * k - 2 * w - j
                assert r >= 0
                grouped[r, j] = grouped.get((r, j), zero) + c * X**k
            for (r, j), f in grouped.items():
                assert not (f % d ** max(0, p - r))
                # Angular leading rows are odd in z. Their anomaly means
                # gain a power of s, even after W is multiplied in.
                assert f.degree() <= q + r + (e == 0 and j % 2 == 1 and r == 0)
    print("PASS four local polynomial bounds and parity")


# For each observable and spin parity list the affine polynomial in n for
# the leading D coefficient of P, followed by the leading D coefficient of Q.
EDGES = {
    ("L", 0): (Q(925, 16384), Q(7403, 4096), Q(1405, 2048)),
    ("L", 1): (Q(337357, 196608), Q(358199, 196608), Q(2631, 16384)),
    ("E", 0): (Q(-24455, 393216), Q(246815, 393216), Q(-9235, 98304)),
    ("E", 1): (Q(-6995, 32768), Q(-62409, 65536), Q(-7805, 49152)),
}


def edge_certificate(families):
    """Determine the first five nontrivial diagonals using proven degree bounds."""
    for (name, b), (slope, intercept, constant) in EDGES.items():
        e = int(name == "E")
        growth = 4 if e else 2 + b
        pp = [(p(d), q(d)) for p, q in families[name][b::2]]
        # [s^j] of the scaled series. Convert x-polynomials to D-polynomials.
        for j in range(6 - e):
            weight = 3 + e + 2 * b - j
            idx = weight % 2
            shift = (weight - 3 * idx) // 2
            order = max(0, j - 3 + e)
            bound = growth + j + order
            assert len(pp) > bound
            vals = Poly(
                [
                    row[idx][n + shift] if n + shift >= 0 else 0
                    for n, row in enumerate(pp)
                ]
            )
            numerator = (vals * d**order).truncate(len(pp))
            assert numerator.degree() <= bound
            if order == 0:
                assert numerator.degree() < 7
            if order == 1:
                assert idx == 1 and numerator(1) == constant
            if order == 2:
                assert idx == 0 and numerator(1) == slope
                assert numerator(1) - numerator.derivative()(1) == intercept
        assert slope and constant and (-intercept / slope).denominator != 1
        for n, (p, q) in enumerate(pp):
            if n >= 7:
                assert p.degree() == n + e + b - 1 and q.degree() == n + e + b - 2
            if n >= 9:
                assert p.leading_coefficient() == slope * n + intercept
                assert q.leading_coefficient() == constant
    print("PASS rational numerators, exact degree thresholds and leading coefficients")


def compare(families):
    sys.path.insert(0, str(HERE.parent))
    import b9_local
    import kerr
    import verify

    def to_sympy(poly):
        return sum(
            (sy.Rational(str(c)) * b9_local.x**i for i, c in enumerate(poly.coeffs())),
            sy.S.Zero,
        )

    b9_local.check(
        {j: (to_sympy(p), to_sympy(q)) for j, (p, q) in enumerate(families["L"][:11])}
    )
    old_cutoff = kerr.N
    kerr.N = 16
    try:
        for name in ("L", "E"):
            comparison = kerr.calculate(energy=name == "E")
            for k, val in enumerate(comparison):
                coeffs = [zero, zero]
                for (_, j, _, _, _, _, idx), frac in val.items():
                    coeffs[idx] = coeffs[idx] + Q(str(frac)) * X**j
                assert tuple(coeffs) == families[name][k], (name, k)
            if name == "E":
                terms = verify.read_published(verify.E, verify.E_SHA)
                for k in range(7, 11):
                    verify.match_series(comparison, terms, k)
    finally:
        kerr.N = old_cutoff
    print("PASS both functions at all 17 spin powers 0 through 16 against kerr.py")
    print("PASS 40 published nonzero energy coefficients through e^20")


def complete_leading(projected):
    """Cross-check the changing PN order and certify nonvanishing at all e in (0,1)."""
    sys.path.insert(0, str(HERE.parent))
    from soft.check import finite_sum

    assert document(100) == json.loads((HERE / "leading.json").read_text())
    for a, (channel, rows) in enumerate(leading(100).items()):
        threshold = 20 + 2 * a
        # Root decomposition, using rho^{-k} + conjugate(rho^{-k}).
        B = Poly([1, Q(-4, 3), Q(1, 2)])
        weights = (B ** (7 + a)).coeffs()
        traces = [Q(2), -B[1]]
        for _ in range(2, len(rows)):
            traces.append(-B[1] * traces[-1] - B[2] * traces[-2])
        first_negative = next(
            k
            for k, (_, _, p, q) in enumerate(rows)
            if k > threshold and (p, q)[a][2] < 0
        )
        assert first_negative == (36, 40)[a]
        for k, (j, origin, p, q) in enumerate(rows):
            assert j == (2 * k + k % 2 if k <= threshold else k + threshold)
            base = projected[channel][k] if k <= threshold else (zero, zero)
            assert (p, q)[1 - a] == base[1 - a]
            if k >= threshold - 1:
                coeff = Q(str(finite_sum(7 + a, k)))
                assert coeff == -sum(
                    c * traces[k - r] / (k - r) for r, c in enumerate(weights)
                )
                amp = coeff * Q(-1560060, 7) * (1 + 2 * a)
                assert (p, q)[a] - base[a] == amp * X**2 * d**5
                assert origin == (
                    "projected+precession" if k <= threshold else "precession"
                )
            else:
                assert (p, q) == base and origin == "projected"
            if k <= threshold:
                # Resolve sign and monotonicity in y=sqrt(1-e^2) on [0,1].
                signed = (-1) ** k * (p(1 - X**2) + X**3 * q(1 - X**2))
                degree = signed.degree()
                bern = [
                    sum(
                        Q(comb(i, r), comb(degree, r)) * signed[r] for r in range(i + 1)
                    )
                    for i in range(degree + 1)
                ]
                assert bern[0] == bern[1] and all(u > v for u, v in pairwise(bern[1:]))
                assert bern[-1] >= 0 and (bern[-1] == 0) == (k > 5)
    print(
        "PASS combined leading terms through spin 100 vs finite sum and root formula, transitions, first sign reversals and Bernstein certificates"
    )


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    axisymmetric()
    local_bounds()
    families = compute(100)
    assert package({c: f[:21] for c, f in families.items()}) == json.loads(
        (HERE / "projected.json").read_text()
    )
    assert compute(13) == {c: f[:14] for c, f in families.items()}
    for name, rows in families.items():
        assert all(p[0] + q[0] == 0 for p, q in rows[6:]), name
    print(
        "PASS saved projected functions through spin 20, odd cutoff and circular limit through spin 100"
    )
    edge_certificate(families)
    complete_leading(families)
    compare(families)


if __name__ == "__main__":
    main()
