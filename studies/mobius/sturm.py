# /// script
# requires-python = ">=3.12"
# dependencies = ["sympy==1.14.0"]
# ///
"""Independent exact sign-free checks of the finite products for G_m."""

from sympy import symbols, Poly, oo, ZZ
from collections import defaultdict

x = symbols("x")
z = Poly(x, x, domain=ZZ)


def product_poly(a, b, m):
    # Compute integer-scaled G_m without floating point or endpoint signs.
    terms = {0: 1}
    for n in range(1, 4 * m, 2):
        out = defaultdict(int)
        for j, d in terms.items():
            out[j] += b**n * d
            out[j + (1 if n % 4 == 1 else -1)] += a**n * d
        terms = out
    numerator = defaultdict(int)
    for j, d in terms.items():
        numerator[j + 1] += d
        numerator[-j] += d
    quo = {m + 1: 0}
    for j in range(m, -m - 1, -1):
        quo[j] = numerator[j + 1] - quo[j + 1]
    assert quo[-m] == numerator[-m] and all(quo[j] == quo[-j] for j in range(m + 1))
    prev, now = Poly(2, x), z
    p = Poly(quo[0], x)
    for j in range(1, m + 1):
        p += now * quo[j]
        prev, now = now, z * now - prev
    return p


for a, b in [(1, 10), (2, 5), (4, 5), (9, 10), (99, 100), (9999, 10000)]:
    for m in [1, 2, 4, 6, 8, 10, 12]:
        p = product_poly(a, b, m)
        assert p.degree() == m and p.gcd(p.diff()).degree() == 0
        assert p.count_roots(-oo, -1) == m
        assert all(x > 0 for x in p.all_coeffs())
    print(a, b, "Sturm all simple below -1 up to m=12", flush=True)
