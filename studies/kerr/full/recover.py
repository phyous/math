"""Recover coefficients from full fixed-spin fluxes before consulting any reference."""

from fractions import Fraction
from math import prod, isqrt
from pathlib import Path
import json
import sys

here = Path(__file__).resolve().parent


def poly(nodes, p):
    # Standard interpolation in the physical horizon parameter kappa.
    out = [0] * len(nodes)
    for i, (xi, yi) in enumerate(nodes):
        row = [1]
        den = 1
        for j, (xj, _) in enumerate(nodes):
            if i == j:
                continue
            row = [(a - xj * b) % p for a, b in zip([0] + row, row + [0])]
            den = den * (xi - xj) % p
        factor = yi * pow(den, -1, p)
        out = [(a + b * factor) % p for a, b in zip(out, row)]
    return out


def extract(d, spin=9):
    assert spin in (9, 11)
    power = 2 if spin == 9 else 4
    size = spin + power
    p = d["prime"]
    points = {int(t): a[2 * spin + 1] for t, a in d["rows"].items()}
    pts = sorted(t for t in points if t > 0)
    assert len(pts) >= size + 2 and len(points) == 2 * len(pts)
    samples = []
    for t in pts:
        q = 2 * t * pow(1 + t * t, -1, p) % p
        k = (t * t - 1) * pow(1 + t * t, -1, p) % p
        assert (q * q + k * k) % p == 1
        odd = [
            (a - b) * pow(k, power, p) * pow(2 * q, -1, p) % p
            for a, b in zip(points[t], points[-t])
        ]
        samples.append((k, odd))
    ans = []
    for j in range(len(samples[0][1])):
        nodes = [(k, row[j]) for k, row in samples]
        coeff = poly(nodes[:size], p)
        for k, y in nodes[size:]:
            assert sum(c * pow(k, i, p) for i, c in enumerate(coeff)) % p == y, (
                "held-out",
                j,
                k,
                p,
            )
        assert poly(nodes, p) == coeff + [0] * (len(nodes) - size)
        ans.append(coeff[-1] * (-1) ** ((spin - 1) // 2) % p)
    return ans


def reconstruct(rows):
    # Euclidean rational reconstruction with the symmetric bound sqrt(P/2).
    a, m = 0, 1
    for p, r in rows:
        a += m * ((r - a) * pow(m, -1, p) % p)
        m *= p
    h = isqrt(m // 2)
    s, t, u, v = m, a, 0, 1
    while t > h:
        q = s // t
        s, t, u, v = t, s - q * t, v, u - q * v
    assert 0 < abs(v) <= h
    out = Fraction(t, v)
    assert all((out.numerator - r * out.denominator) % p == 0 for p, r in rows)
    return str(out)


def collect(files, spin=9):
    ds = [json.loads(f.read_text()) for f in files]
    vals = [extract(d, spin) for d in ds]
    K = min(map(len, vals))
    primes = [d["prime"] for d in ds]
    assert len(primes) == len(set(primes))
    result = {
        2 * j: reconstruct([(p, arr[j]) for p, arr in zip(primes, vals)])
        for j in range(K)
    }
    return result


if __name__ == "__main__":
    files = [Path(f) for f in sys.argv[1:]] or [
        here / "results" / name for name in ("normal.json", "real.json", "complex.json")
    ]
    print(json.dumps(collect(files), indent=2))
