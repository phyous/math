# /// script
# requires-python = ">=3.12"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Integer certificates for the square-class obstruction. No floating point."""

import itertools
import math
import sys
from flint import nmod_poly

LIMIT = 1_000_000
MOD = 1_000_000_007


def product(a, b):
    return (a * b).truncate(LIMIT + 1)


def series(j):
    coeff = [0] * (LIMIT + 1)
    for x in range(math.isqrt(LIMIT) + 1):
        coeff[x * x] = (1 if not x else 2) * pow(x, 2 * j, MOD) % MOD
    return nmod_poly(coeff, MOD)


def angular():
    theta, square, fourth = map(series, range(3))
    r = product(theta, theta)
    s = product(theta, r)
    h = product(fourth, r)

    def moment(j):
        return nmod_poly([int(r[i]) * pow(i, j, MOD) % MOD for i in range(LIMIT + 1)], MOD)

    # First and transverse coordinates of q i q* at each quaternion norm.
    along = (
        2 * product(r, moment(4))
        - 8 * product(moment(1), moment(3))
        + 6 * product(moment(2), moment(2))
    )
    transverse = 32 * product(product(fourth, fourth), r) + 96 * product(
        product(square, square), product(square, square)
    )
    return s, h, 5 * (along + 2 * transverse), product(r, r)


def census():
    primes = bytearray([1]) * (LIMIT + 1)
    cores = bytearray(primes)
    primes[:2] = b"\x00\x00"
    for p in range(2, math.isqrt(LIMIT) + 1):
        if primes[p]:
            primes[p * p :: p] = bytes((LIMIT - p * p) // p + 1)
            cores[p * p :: p**2] = bytes(LIMIT // (p * p))
    return primes, cores


def P(x, y, z):
    return 5 * (x**4 + y**4 + z**4) - 3 * (x * x + y * y + z * z) ** 2


def direct_ternary(bound):
    sums = [0] * (bound + 1)
    for a in range(math.isqrt(bound) + 1):
        for b in range(math.isqrt(bound - a * a) + 1):
            for c in range(math.isqrt(bound - a * a - b * b) + 1):
                sums[a * a + b * b + c * c] += 2 ** ((a > 0) + (b > 0) + (c > 0)) * P(a, b, c)
    return sums


def direct_quaternions(p):
    vals = []
    for a, b, c in itertools.product(range(math.isqrt(p) + 1), repeat=3):
        n = p - a * a - b * b - c * c
        if n < 0 or math.isqrt(n) ** 2 != n:
            continue
        d = math.isqrt(n)
        for A, B, C, D in itertools.product(*(({x, -x}) for x in (a, b, c, d))):
            vals.append(
                P(A * A + B * B - C * C - D * D, 2 * (B * C + A * D), 2 * (B * D - A * C))
            )
    assert len(vals) == 8 * (p + 1) and sum(vals) % 16 == 0
    return sum(vals) // 16


def main():
    assert sys.flags.optimize == 0
    primes, cores = census()
    s, h, u, v = angular()
    S = lambda n: (15 * int(h[n]) - 3 * n * n * int(s[n])) % MOD
    B = lambda p: (int(u[p]) - 3 * p**4 * int(v[p])) * pow(16, -1, MOD) % MOD
    covered = sum(1 for t in range(1, LIMIT + 1) if cores[t] and t % 8 != 7)
    zero = [t for t in range(1, LIMIT + 1) if cores[t] and t % 8 != 7 and not S(t)]
    print("Represented squarefree cores:", covered, "zero residues:", zero[:15])
    odd = [p for p in range(3, LIMIT + 1, 2) if primes[p]]
    assert all(int(v[p]) == 8 * (p + 1) % MOD for p in odd)
    roots = [p for p in odd if not B(p)]
    print("Odd primes:", len(odd), "zero residues:", roots[:15])
    assert not zero and not roots
    # Independent direct sums, with no generating functions.
    T = direct_ternary(10000)
    assert all(T[n] % MOD == S(n) for n in range(1, len(T)))
    tested = 0
    for p in odd:
        if p > 200:
            break
        b = direct_quaternions(p)
        assert b % 2 == 0 and B(p) == b % MOD
        if p == 3:
            assert b == -156
        for n in range(1, (len(T) - 1) // (p * p) + 1):
            legendre = pow(-n, (p - 1) // 2, p)
            if legendre == p - 1:
                legendre = -1
            assert (
                T[n * p * p]
                + legendre * p**4 * T[n]
                + (p**9 * T[n // (p * p)] if n % (p * p) == 0 else 0)
                == b * T[n]
            )
            tested += 1
    print(
        "Direct signed triples through 10000, direct quaternions through 200, recurrence checks:",
        tested,
    )
    assert T[4] == 16 * T[1] and T[7] == 0 and T[9] == -75 * T[1]
    print("Control S(7) =", T[7], "S(9) / S(1) =", T[9] // T[1])


if __name__ == "__main__":
    main()
