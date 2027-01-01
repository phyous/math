"""Direct polarization eigenvalues for the four-axis design and randomized controls."""

from math import cos, hypot, pi, sin, sqrt
from random import Random


def cone(u, angles):
    # Kernel diag(1+u,1-u,-2). Use cylindrical coordinates.
    axes = []
    for a in angles:
        r = sqrt(2 / (3 + u * cos(2 * a)))
        axes.append((r * cos(a), r * sin(a), sqrt(1 - r * r)))
    return axes


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def eigen(axes, z, angle):
    # Construct a horizontal transverse vector and a meridional one.
    # Minimize over every unit singular trace-free matrix on this plane.
    e = (-sin(angle), cos(angle), 0.0)
    f = (-z * cos(angle), -z * sin(angle), sqrt(1 - z * z))
    a = b = d = 0.0
    for v in axes:
        x = dot(v, e)
        y = dot(v, f)
        plus = (x * x - y * y) / sqrt(2)
        cross = sqrt(2) * x * y
        a += plus * plus
        b += plus * cross
        d += cross * cross
    return 0.5 * (a + d - hypot(a - d, 2 * b))


opt = cone(0, [0, pi, pi / 4, 5 * pi / 4])
at = []
for j in range(-120, 121):
    for k in range(180):
        v = eigen(opt, j / 120, k * pi / 180)
        assert v >= 1 / 9 - 1.0e-13
        if j == 0:
            assert abs(v - 1 / 9) < 1.0e-13
            at.append(v)
print(
    "Verified 43,380 polarizations minimized over phase and",
    len(at),
    "equatorial ties.",
)
rng = Random(778902)
for j in range(10000):
    u = rng.random() if j % 2 else 0
    az = [rng.uniform(0, 2 * pi) for _ in range(4)]
    a = cone(u, az)
    vals = [eigen(a, 0, t + pi / 2) for t in (0, pi / 8, -pi / 8)]
    assert min(vals) < 1 / 9 + 1.0e-14
print("Upper witness valid in 10,000 independent conic layouts.")
# Keeping the fourth harmonic zero alone does not ensure optimality.
equal = cone(0, [0, pi / 4, pi / 2, 3 * pi / 4])
w = min((eigen(equal, j / 50, k * pi / 40), j, k) for j in range(51) for k in range(80))
assert w[0] < 0.08
print("Negative control, four distinct azimuths at 45-degree intervals:", w)
