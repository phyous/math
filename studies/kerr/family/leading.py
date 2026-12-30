"""Combine the local projection and precession harmonic at their first PN orders."""

import argparse
import json

if __package__:
    from .sequence import Poly, Q, X, compute, d, zero
else:
    from sequence import Poly, Q, X, compute, d, zero


def log_coefficients(power, cutoff):
    """Coefficients of F = B^power log B, via B F' - power B' F = B^power B'."""
    B = Poly([1, Q(-4, 3), Q(1, 2)])
    forcing = B**power * B.derivative()
    coeff = [Q(0)]
    for k in range(1, cutoff + 1):
        term = forcing[k - 1] + B[1] * (power + 1 - k) * coeff[k - 1]
        if k >= 2:
            term += B[2] * (2 * power + 2 - k) * coeff[k - 2]
        coeff.append(term / k)
    return coeff


def leading(maxspin):
    """Each row is (v power, origin, P, Q) at the indicated spin power."""
    if maxspin < 0:
        raise ValueError("Spin cutoff must be nonnegative")
    local = compute(min(22, maxspin))
    result = {}
    for a, channel in enumerate(("L", "E")):
        log = log_coefficients(7 + a, maxspin)
        prefactor = Q(-1560060, 7) * (1 + 2 * a)
        shape = X**2 * d**5
        rows = []
        for k in range(maxspin + 1):
            ordinary = 2 * k + k % 2
            soft = k + 20 + 2 * a
            pair = [zero, zero]
            origin = []
            if ordinary <= soft:
                pair = list(local[channel][k])
                origin.append("projected")
            if soft <= ordinary:
                pair[a] = pair[a] + prefactor * log[k] * shape
                origin.append("precession")
            rows.append((min(ordinary, soft), "+".join(origin), *pair))
        result[channel] = rows
    return result


def document(maxspin):
    return {
        "scope": "Proposed first explicit spin terms of outgoing equatorial Kerr fluxes at fixed 0 < e < 1. Depends on the matching, orbit and soft-frequency arguments. Excludes absorption.",
        "normalization": {
            "L": "(32/5) (mu^2/M) v^7 (1-e^2)^(3/2)",
            "E": "(32/5) (mu/M)^2 v^10 (1-e^2)^(3/2)",
        },
        "format": "q^k v^j [P(x)+(1-x)^(3/2) Q(x)] with x=e^2. Coefficients in ascending order, empty list is zero. The v exponent j is relative to the normalization.",
        **{
            channel: [
                {
                    "k": k,
                    "j": j,
                    "origin": origin,
                    "P": list(map(str, p.coeffs())),
                    "Q": list(map(str, q.coeffs())),
                }
                for k, (j, origin, p, q) in enumerate(rows)
            ]
            for channel, rows in leading(maxspin).items()
        },
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-spin", type=int, default=100)
    args = parser.parse_args()
    print(json.dumps(document(args.max_spin), indent=2))
