"""Check the e^4 precession correction by fixed-spin circular-frequency expansions.

Only the comparison stage reads the projected calculation and saved answers.
Run with python-flint 0.9.0. See epicyclic.md for the physical inputs.
"""

import json
import sys
from math import comb, factorial
from pathlib import Path

from flint import ctx
from flint import fmpq as Q
from flint import fmpq_poly as Poly
from flint import fmpq_series as Series

ROOT = Path(__file__).resolve().parent.parent
LIMIT = 100


def radial_log():
    """Schwarzschild wave-zone overlap for R/Delta^2, X=i omega r, b=i M omega."""

    # Operators at b^j applied to X^n. Dictionary keys are output powers.
    def op(j, n):
        return (
            {n: n * (n + 5), n + 1: -4, n + 2: -1},
            {n - 1: -2 * n * (2 * n + 7), n: 12},
            {n - 2: 4 * n * (n + 2)},
        )[j]

    # Set the regular growing homogeneous normalization to one.
    f = {(0, 0): Q(1), (1, 0): Q(0)}

    def residual(k, power):
        return sum(
            value * op(k - j, n).get(power, 0) for (j, n), value in f.items() if j <= k
        )

    for k, n in [(0, 1), (0, 2), (1, 1), (2, -1)]:
        f[k, n] = -residual(k, n) / op(0, n)[n]
        assert residual(k, n) == 0
    assert residual(1, 0) == 0  # no first-order logarithm
    # The coefficient of X^0 in L_0 log X is 5. Squaring and b^2 < 0 give -2.
    return -2 * (-residual(2, 0) / 5)


def newtonian_moment():
    # True anomaly. The order-e^j term in (1+e cos chi)^(-4) has
    # Fourier coefficient at +2 only if j>=2 and j-2 is even.
    z = Poly([0, 1])

    # Multiply by z^j to remove the negative powers of z=exp(i chi).
    def harmonic(j):
        return (-1) ** j * comb(3 + j, j) * (((1 + z**2) / 2) ** j)[j + 2]

    assert harmonic(0) == harmonic(1) == 0
    return harmonic(2)


def fluxes(q, constant):
    """PN expansions in v at a fixed rational physical spin q."""
    v = Series([0, 1])
    phi = (1 + q * v**3).inv()
    radial = phi * (1 - 6 * v**2 + 8 * q * v**3 - 3 * q**2 * v**4).sqrt()
    # Check radial frequency against the curvature of the circular Carter potential.
    norm = 1 - 3 * v**2 + 2 * q * v**3
    energy2 = (1 - 2 * v**2 + q * v**3) ** 2 / norm
    J2 = (1 - 2 * q * v**3 + q**2 * v**4) ** 2 / norm  # (v L_z/M)^2
    ut2 = (1 + q * v**3) ** 2 / norm
    curvature = -6 * (energy2 - 1) / v**2 - 6 + J2 + q**2 * v**2 * (1 - energy2)
    residual = curvature - ut2 * radial**2
    assert residual.prec > LIMIT + 22 and not residual.length()
    w = 2 * (phi - radial)
    assert w.valuation() == 2
    # Split log(v*w) into its spin-independent leading monomial log and log(unit).
    unit = w / (w[2] * v**2)
    log = unit.log()
    result = []
    for p in (5, 6):
        prefactor = constant * (w / 2) ** p * (v**3 * w) ** 2
        variable = prefactor * log
        assert min(prefactor.prec, variable.prec) > LIMIT + 22
        result.append((prefactor, variable))
    return result


def coefficient(grid, k, step, shift=0):
    """Leading coefficient of a polynomial of degree <= k on a uniform spin grid."""
    diff = sum((-1) ** (k - i) * comb(k, i) * grid[i + shift] for i in range(k + 1))
    return diff / (step**k * factorial(k))


def solve():
    constant = radial_log() * newtonian_moment() ** 2
    # Two spare nodes allow a translated stencil at every order, including k=100.
    step = Q(1, 52)
    old = ctx.cap
    try:
        ctx.cap = LIMIT + 28
        grid = [fluxes(i * step, constant) for i in range(-51, 52)]
    finally:
        ctx.cap = old
    values = {}
    for a, channel in enumerate(("L", "E")):
        onset = grid[0][a][0].valuation()
        assert onset == 20 + 2 * a
        for k in range(onset - 1, LIMIT + 1):
            for part in (0, 1):
                samples = [g[a][part][onset + k] for g in grid]
                c = coefficient(samples, k, step)
                assert c == coefficient(samples, k, step, 2)
                if part == 0:
                    assert c == 0  # no leading monomial log on this diagonal
                else:
                    assert c
                    values[channel, k] = (onset + k, c)
    return values


def compare(values):
    # Only here consult the saved combined rows and remove any local contribution.
    sys.path.insert(0, str(ROOT))
    from family.sequence import compute

    local = compute(22)
    saved = json.loads((ROOT / "family/leading.json").read_text())
    for (channel, k), (j, c) in values.items():
        row = saved[channel][k]
        assert (row["k"], row["j"]) == (k, j)
        p, q = [list(map(Q, row[key])) + [Q(0)] * 3 for key in ("P", "Q")]
        if j == 2 * k + k % 2:
            p0, q0 = local[channel][k]
            p = [p[i] - p0[i] for i in range(3)]
            q = [q[i] - q0[i] for i in range(3)]
        assert p[0] + q[0] == 0 and p[1] + q[1] - Q(3, 2) * q[0] == 0
        assert p[2] + q[2] - Q(3, 2) * q[1] + Q(3, 8) * q[0] == c, (channel, k)
    print(
        f"PASS {len(values)} exact e^4 corrections through spin {LIMIT}, both stencils"
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    print(
        "Schwarzschild flux log factor",
        radial_log(),
        "Newtonian e^2 moment",
        newtonian_moment(),
    )
    results = solve()
    for channel, start in [("L", 19), ("E", 21)]:
        for k in range(start, start + 3):
            j, c = results[channel, k]
            print(f"{channel} e^4 q^{k} v^{j}  {c}")
    compare(results)
