"""Killed cusp independent contrast, no profile fitting or external data."""

from math import exp, expm1, fsum, log, pi, sqrt


def squared_ratio(b, t):
    # Integrate vertical propagator from drifted heat equation (drift h=1).
    e0 = max(0, b - 12 * sqrt(t))
    e1 = b + 12 * sqrt(t)
    steps = 12000
    dx = (e1 - e0) / steps

    def density(y):
        return exp(y - (y - b + t) ** 2 / (4 * t) - log(4 * pi * t) / 2) * (
            -expm1(-b * y / t)
        )

    return (
        dx
        * fsum(
            density(e0 + (i + 0.5) * dx) ** 2 * exp(-(e0 + (i + 0.5) * dx))
            for i in range(steps)
        )
        / (exp(b - t / 2) / sqrt(8 * pi * t))
    )


errors = []
for t in [2, 5, 10, 20, 50, 100]:
    for z in [0.01, 0.1, 0.5, 1.0, 1.5, 2.0, 5.0]:
        ans = squared_ratio(z * sqrt(t), t)
        target = -expm1(-z * z / 2)
        errors.append(abs(ans - target))
print(len(errors), max(errors))
assert max(errors) < 1e-10
