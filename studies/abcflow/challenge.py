"""Check the one-sign alternative directly in a periodic box.
Use physical frequencies (wave numbers, envelope sidebands) and complex spin
projectors. No Navier-Stokes time-stepping or assertion about blowup.
"""

from collections import defaultdict
from itertools import pairwise, product
from math import log, pi, sqrt

axes = tuple(tuple(int(j == i) for j in range(3)) for i in range(3))
O = (0, 0, 0)


def plus(a, b):
    return tuple(x + y for x, y in zip(a, b))


def scaled(c, a):
    return tuple(c * x for x in a)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def mag(a):
    return sqrt(sum(abs(x) ** 2 for x in a))


def curl(k, a):
    return tuple(1j * (k[i - 2] * a[i - 1] - k[i - 1] * a[i - 2]) for i in range(3))


def leray(k, a):
    return plus(a, scaled(-dot(k, a) / dot(k, k), k))


def spin(k, a):
    return scaled(0.5, plus(leray(k, a), scaled(1 / mag(k), curl(k, a))))


# This positive real envelope is not even. Its square has complex coefficients.
phi = {O: 1}
for q, b in [((2, 1, 3), 0.125j), ((3, -2, 1), 0.04 + 0.1j), ((-2, 1, 3), -0.05j)]:
    phi[q] = b
    phi[scaled(-1, q)] = b.conjugate()
phi2 = defaultdict(complex)
for a, b in product(phi, repeat=2):
    phi2[plus(a, b)] += phi[a] * phi[b]


def audit(N, strength):
    u = {}
    for j, c in enumerate(strength):  # cyclic order B, C, A
        for sign in (1, -1):
            wave = plus(axes[j - 1], scaled(-1j * sign, axes[j - 2]))
            for q, b in phi.items():
                k = plus(scaled(sign * N, axes[j]), q)
                z = curl(k, scaled(0.5 * c * b, wave))
                v = spin(k, z)
                assert mag(plus(curl(k, v), scaled(-mag(k), v))) < 1e-8
                assert abs(dot(k, v)) < 1e-8
                assert mag(plus(v, scaled(-1, z))) <= 2 * mag(q) * abs(b * c) + 1e-9
                u[k] = v
    for k, v in u.items():
        vn = tuple(x.conjugate() for x in u[scaled(-1, k)])
        assert mag(plus(v, scaled(-1, vn))) < 1e-10
    denom = sum(mag(v) ** 2 * mag(k) for k, v in u.items())
    frac = (
        sum(dot(tuple(x.conjugate() for x in v), curl(k, v)) for k, v in u.items())
        / denom
    )
    assert abs(frac - 1) < 1e-10
    # Heat-stress integral with the output heat factor retained at its
    # value at time zero. Compare all nonconstant envelope-square modes.
    err = 0
    for j, b in phi2.items():
        if j == O:
            continue
        kick = O
        for k, v in u.items():
            h = plus(j, scaled(-1, k))
            if h not in u:
                continue
            kick = plus(kick, scaled(-1j * dot(j, u[h]) / (dot(k, k) + dot(h, h)), v))
        expected = scaled(0.25j * b, tuple(c * c * x for c, x in zip(strength, j)))
        err = max(err, mag(leray(j, plus(kick, scaled(-1, expected)))))
    return err


for strength in [(1, -1, 1), (1, 0, 0), (1, 1, -2), (3, 1, -2)]:
    errors = [audit(n, strength) for n in (40, 160, 640, 2560)]
    print(strength, errors)
    assert errors[0] > 1e-5 and errors[-1] < 0.025 * errors[0]
    assert all(y < 0.35 * x for x, y in pairwise(errors))


# Cost check for a transverse vs an isotropic radial log plateau. On [1,R]
# take the linear ramp in log(r) for the plateau itself (H^1 model only).
# Its integral in dimension d is area * integral r^(d-3) dr / log(R)^2.
def cost(R, d):
    return 2 * pi / log(R) if d == 2 else 4 * pi * (R - 1) / log(R) ** 2


small, large = 2**10, 2**100
assert abs(cost(small, 2) / cost(large, 2) - 10) < 1e-10
assert cost(large, 3) > 1e20 * cost(small, 3)
print("PASS positive spin, all", len(phi2) - 1, "low modes, and transverse cost")
