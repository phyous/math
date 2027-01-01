"""Coherent survival tests, Python 3.10+ with the standard library only."""

from math import pi, cos, sin, sqrt, log2, fsum
from cmath import exp
from random import Random


def legendre(n):
    # Gauss-Legendre on [0,1] by Newton's method.
    def value_derivative(x):
        a, b = 1, x
        for j in range(2, n + 1):
            a, b = b, ((2 * j - 1) * x * b - (j - 1) * a) / j
        return b, n * (a - x * b) / (1 - x * x)

    rule = []
    for i in range(n):
        x = cos(pi * (i + 0.75) / (n + 0.5))
        for _ in range(12):
            p, dp = value_derivative(x)
            x -= p / dp
        _, dp = value_derivative(x)
        rule.append(((1 + x) / 2, 1 / ((1 - x * x) * dp * dp)))
    for j in range(2 * n):
        assert abs(fsum(w * x**j for x, w in rule) - 1 / (j + 1)) < 1e-14
    return rule


def pauli(pair, length, density):
    # In the electron basis. lambda=1.5, w_minus=.8 and w_plus=.2.
    # Drop the scalar part. The remaining Hamiltonian is [[z,x],[x,-z]].
    u, v = pair
    z = -0.45 + density / 2
    x = 0.60
    w = sqrt(x * x + z * z)
    c = cos(w * length)
    s = -1j * sin(w * length) / w
    return c * u + s * (z * u + x * v), c * v + s * (x * u - z * v)


def signal(s, a):
    # Two radial jumps above a constant base and one return jump.
    # The sine of the transition angle gives better relative precision
    # for grazing rays than subtracting two numbers close to one.
    radii = [sqrt(max(0, s - j * a)) for j in range(4)] + [0.0]
    half = [(l - r, d) for l, r, d in zip(radii, radii[1:], [0.5, 0.625, 0.425, 0.5])]
    u, v = 1.0, 0.0
    for length, density in half + half[::-1]:
        u, v = pauli((u, v), length, density)
    base = pauli((1.0, 0.0), 2 * sqrt(s), 0.5)[1]
    assert abs(abs(u) ** 2 + abs(v) ** 2 - 1) < 5e-15
    return abs(base) ** 2 - abs(v) ** 2


def shell(k, rule):
    # a=2^-k. Use ds as line measure and omit a common 4*pi^2.
    a = 2 ** (-k)
    edges = [a, 2 * a, 3 * a] + [2 ** (-i) for i in range(k - 2, -1, -1)]
    sums = [[], [], []]
    for start, end in zip(edges, edges[1:]):
        for x, w in rule:
            s = start + (end - start) * x * x
            q = 2 * (end - start) * x * w * signal(s, a) ** 2
            for values in sums:
                values.append(q)
                q /= 2 * sqrt(s)
    volume = lambda j: 4 * pi / 3 * (1 - j * a) ** 1.5
    f = sqrt((volume(1) - volume(2)) * 0.125**2 + (volume(2) - volume(3)) * 0.075**2)
    return [f] + [sqrt(fsum(z)) for z in sums]


def layers():
    # Same moment cancellation as (25) with a discontinuous BV shell.
    coarse = legendre(20)
    fine = legendre(36)
    print("a,field,d0,dHalf,d1")
    err = 0.0
    rows = []
    for k in range(4, 15):
        row = shell(k, fine)
        err = max(err, max(abs(x / y - 1) for x, y in zip(row, shell(k, coarse))))
        print(",".join("%.10g" % x for x in [2 ** (-k)] + row))
        rows.append(row)
    print("max relative quadrature difference", err)
    assert err < 2e-7
    slopes = [log2(x / y) for x, y in zip(rows[-2], rows[-1])]
    print("last dyadic orders", slopes)
    target = [0.5, 2.5, 2.25, 2.0]
    assert max(abs(a - b) for a, b in zip(slopes, target)) < 0.003


MASS = (-0.5, 0.08, 0.5)
WEIGHTS = (0.64, 0.29, 0.07)
E = tuple(sqrt(w) for w in WEIGHTS)
MU = sum(d * w for d, w in zip(MASS, WEIGHTS))
THIRD = sum((d - MU) ** 3 * w for d, w in zip(MASS, WEIGHTS))


def electron(x):
    return sum(a * b for a, b in zip(E, x))


def evolve(state, segments, lam, h):
    # Alternative to the two-state formula. Apply the uncentered full
    # matrix exponential to a vector by its power series, layer by layer.
    for length, density in segments:
        y = state
        for n in range(1, 65):
            p = h * density * electron(y)
            y = tuple(
                -1j * length / n * (lam * d * q + c * p) for d, q, c in zip(MASS, y, E)
            )
            state = tuple(x + z for x, z in zip(state, y))
            if max(map(abs, y)) < 1e-23:
                break
        else:
            raise AssertionError("Taylor truncation")
    return state


def insertion(left, right, lam, h):
    x = evolve(E, left, lam, h)
    y = evolve(E, right, lam, h)
    z = evolve(x, right, lam, h)
    return 2 * h * (electron(x) * electron(y) * electron(z).conjugate()).imag


def three_states():
    rnd = Random(271828)
    err = 0.0
    for trial in range(96):
        lam = rnd.uniform(0.6, 3.0)
        h = 1 / lam if trial % 2 else 1.0
        layers = [(rnd.uniform(0.02, 0.28), rnd.uniform(-1, 2)) for _ in range(7)]
        i = rnd.randrange(1, 7)
        left, right = layers[:i], layers[i:]
        x = evolve(E, left, lam, h)

        def prob(kick):
            # Direct phase plate on the electron component.
            delta = (exp(-1j * h * kick) - 1) * electron(x)
            u = tuple(y + delta * ej for y, ej in zip(x, E))
            return abs(electron(evolve(u, right, lam, h))) ** 2

        eps = 1e-4
        fd = (prob(eps) - prob(-eps)) / (2 * eps)
        err = max(err, abs(fd - insertion(left, right, lam, h)))
        rev = evolve(E, layers[::-1], lam, h)
        assert abs(prob(0) - abs(electron(rev)) ** 2) < 1e-14
    print("96 three-state kicks, max derivative error", err)
    assert err < 5e-9
    # A nonsymmetric, discontinuous shrinking profile. Remove its matter
    # coefficient by linear combination of two inverse energies.
    for convention in (0, 1):
        discrepancies = []
        for scale in [2 ** (-n) for n in range(1, 7)]:
            vals = []
            for lam in [1.1, 2.4]:
                h = lam ** (-convention)
                left = [(0.1 * scale, 1.7), (0.2 * scale, 0.4)]
                right = [(0.4 * scale, 2.0), (0.3 * scale, -0.1)]
                w = insertion(left, right, lam, h)
                vals.append((lam / h, w / (scale**3 * 0.21 * h * h * lam * lam)))
            (x, a), (y, b) = vals
            discrepancies.append(abs((a - b) / (x - y) + THIRD))
        order = log2(discrepancies[-2] / discrepancies[-1])
        print("two-energy grazing error", convention, discrepancies[-1], "order", order)
        assert discrepancies[-1] < 5e-6 and 1.95 < order < 2.05


if __name__ == "__main__":
    layers()
    three_states()
