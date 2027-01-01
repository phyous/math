"""Separate exact test of the four-block cancellation by spectral characters.

A is a fixed balanced diagonal Pauli. B is a formal linear combination
of four distinct commuting Paulis labelled 001,010,100,111 on 3 qubits,
tensored with identity. The unitary calculation applies Schur's lemma
to (Tr(A U B U*))^m. The state calculation uses Dirichlet moments.
No Gram matrix inversion or truncation of a permutation path sum.
"""

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import factorial, prod


def partitions(n, bound):
    if n == 0:
        yield ()
    for i in range(min(n, bound), 0, -1):
        for rest in partitions(n - i, i):
            yield (i,) + rest


def class_denom(mu):
    return prod(k**v * factorial(v) for k, v in Counter(mu).items())


@cache
def character(shape, cycles):
    # Coefficient of x^(shape+staircase) in Vandermonde times power sums.
    # Subtract a cycle exponent and put the new exponents back in order,
    # using antisymmetry. Equal exponents imply a zero coefficient.
    if not cycles:
        assert not any(shape)
        return 1
    total = 0
    for i, x in enumerate(shape):
        n = len(shape)
        shifted = [a + n - 1 - j for j, a in enumerate(shape)]
        shifted[i] -= cycles[0]
        if shifted[i] < 0 or len(set(shifted)) != n:
            continue
        sign = (-1) ** sum(v > shifted[i] for v in shifted[i + 1 :])
        shifted.sort(reverse=True)
        new = tuple(a - (n - j - 1) for j, a in enumerate(shifted))
        total += sign * character(new, cycles[1:])
    return total


def multinomial(v):
    return factorial(sum(v)) // prod(map(factorial, v))


@cache
def coefficient(cycles, powers):
    # Product of normalized traces of B^k. The only parity patterns
    # on the four labels that survive the trace are 0000 and 1111.
    if not cycles:
        return int(not any(powers))
    ans = 0
    for u in product(*(range(i + 1) for i in powers)):
        if sum(u) != cycles[0] or len({x % 2 for x in u}) != 1:
            continue
        rest = tuple(x - j for x, j in zip(powers, u, strict=True))
        ans += multinomial(u) * coefficient(cycles[1:], rest)
    return ans


def odd_df(n):
    return prod(range(1, n + 1, 2))


def contents(shape):
    return [j - i for i, x in enumerate(shape) for j in range(x)]


def test(powers):
    m = sum(powers)
    scale = prod(factorial(t) // odd_df(t) for t in powers)
    # Each univariate specialization uses the Pauli trace table above.
    shapes = list(partitions(m, m))
    cycles = [mu for mu in shapes if all(k % 2 == 0 for k in mu)]
    co = {mu: coefficient(mu, powers) for mu in cycles}
    # State. Multiply the coefficient of the monomial in h_m(B) by
    # m!, divide by its multinomial, and then by the odd factorials.
    state = defaultdict(F)
    for mu in cycles:
        state[m // 2 - len(mu)] += F(scale * co[mu], class_denom(mu))
    assert state[0] == 0 and state[1] == 6
    # Channel. E Tr(A U B U*)^m = sum f_l s_l(A)s_l(B)/s_l(1^d).
    # The ratio f_l/s_l(1^d) is m! / product over boxes (d+content).
    first = defaultdict(F)
    exact = {d: F(0) for d in (16, 64, 256, 4096)}
    for lam in shapes:
        a, b = defaultdict(F), defaultdict(F)
        for mu in cycles:
            t = F(character(lam, mu), class_denom(mu))
            a[len(mu)] += t
            b[len(mu)] += t * co[mu]
        content = contents(lam)
        for r, x in a.items():
            for s, y in b.items():
                if x * y == 0:
                    continue
                z = scale * x * y
                inv = m - r - s
                assert inv >= 1
                first[inv] += z
                first[inv + 1] -= sum(content) * z
                for d in exact:
                    exact[d] += z * F(d ** (r + s), prod(d + h for h in content))
    assert first[1] == 0 and first[2] == -6
    scaled = {d: exact[d] * d**2 for d in exact}
    assert abs(scaled[4096] + 6) < F(1, 500)
    return [float(t) for t in scaled.values()]


if __name__ == "__main__":
    print("Odd powers and d^2 times the normalized Haar channel moment")
    print("d=16,64,256,4096. Leading terms are -6 for channels and +6 for states.")
    for m in range(4, 13, 2):
        for v in partitions(m, m):
            if len(v) == 4 and all(x % 2 for x in v):
                print(v, test(v))
