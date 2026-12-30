"""Check the two required orders from the exact equatorial Kerr equations.

Lengths are in pM, mass in these units is v^2, and u=1/r.
D=1-e^2. H denotes the scaled leading angular momentum (positive root).
"""

import sympy as s

A, u, D, v, H = s.symbols("A u D v H")
H2 = (1 - D * A**2) ** 2 + 4 * A**2
K = A**2 - 2 * v * A * H
J = H + v * A * (D - 4 - D**2 * A**2)
E = 1 + v**2 * (-D + D**2 * K) / 2
L = v * J
r = 1 / u
g = r**2 + A**2
delta = g - 2 * v**2 * r
# Carter equations in units pM
R = (g * E - A * L) ** 2 - delta * (r**2 + (L - A * E) ** 2)
dt = ((r * g + 2 * v**2 * A**2) * E - 2 * v**2 * A * L) / (r * delta)
dp = (2 * v**2 * A * E + (r - 2 * v**2) * L) / (r * delta)


def check(expr, n):
    num = s.cancel(expr).as_numer_denom()[0].expand()
    for k in range(n):
        residual = s.rem(num.coeff(v, k), H**2 - H2, H)
        assert s.expand(residual) == 0, (k, residual)


check(dt - 1, 2)
check(dp - v * (J + 2 * v * A * u) / g, 3)
check(R / r**4 - v**2 * (2 * u - u**2 - D) * (1 - (D + 2 * u) * K), 4)
print("PASS Kerr time, azimuth and both radial turning points at the retained orders")
