# /// script
# requires-python = ">=3.12"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Independent coefficient controls. The candidate proof does not assume either identity."""

from flint import nmod_poly
from math import isqrt


def compare():
    from check import LIMIT as n, MOD as p, angular, census

    def mul(a, b):
        return (a * b).truncate(n + 1)

    def power(a, k):
        for _ in range(k):
            a = mul(a, a)
        return a

    def series(items):
        coeff = [0] * (n + 1)
        for i, x in items:
            if i <= n:
                coeff[i] = x % p
        return nmod_poly(coeff, p)

    count, fourth, five, quad = angular()
    # Pache, Lemma 24, at rank 3. theta2(q)/2=q^(1/4) sum q^(j(j+1)).
    t4 = series((j * j, (2 if j else 1) * (-1) ** j) for j in range(isqrt(n) + 1))
    a = series((j * (j + 1), 1) for j in range(isqrt(n) + 1))
    delta = power(mul(t4, a), 2)
    expected = mul(count, delta)
    assert all(
        (15 * int(fourth[i]) - 3 * i * i * int(count[i]) - 12 * int(expected[i - 1])) % p == 0
        for i in range(1, n + 1)
    )
    print("Pache's degree-four theta expression matched at", n, "indices.")

    # Separately compare with eta(z)^8 eta(2z)^8 times 2E2(2z)-E2(z).
    # Use Euler's pentagonal theorem and odd divisor sums. This is a cross-check.
    def eta(m):
        return series(
            (m * j * (3 * j - 1) // 2, (-1 if j % 2 else 1))
            for j in range(-isqrt(n), isqrt(n) + 1)
        )

    eisen = [0] * (n + 1)
    eisen[0] = 1
    for d in range(1, n + 1, 2):
        for i in range(d, n + 1, d):
            eisen[i] += 24 * d
    test = mul(power(mul(eta(1), eta(2)), 3), nmod_poly(eisen, p))
    indices = [q for q, ok in enumerate(census()[0]) if ok and q > 2]
    assert all(
        (int(five[q]) - 3 * q**4 * int(quad[q]) - 16 * int(test[q - 1])) % p == 0
        for q in indices
    )
    print("Separate weight-ten product matched at", len(indices), "odd primes.")


if __name__ == "__main__":
    compare()
