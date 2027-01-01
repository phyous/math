"""Cumulants and wrap-around terms for a spin measurement. Rational throughout."""
from fractions import Fraction as Q
from math import comb
from itertools import product


ORDER = 12


def exact(n, closed):
    length = n if closed else n + 1
    counts = [0] * (n + 1)
    for bits in product((0, 1), repeat=length):
        d = sum(bits[i] != bits[(i + 1) % length] for i in range(n))
        counts[d] += 2 ** bits.count(0)
    assert sum(counts) == 3**length, "normalization"
    if closed:
        assert not any(counts[1::2]), "ring parity"
    return [
        Q(sum(q * d**j for d, q in enumerate(counts)), 3**length)
        for j in range(ORDER + 1)
    ]


def cumulants(raw):
    assert raw[0] == 1
    vals = [Q(0)]
    for k in range(1, len(raw)):
        correction = sum(
            comb(k - 1, j - 1) * vals[j] * raw[k - j] for j in range(1, k)
        )
        vals.append(raw[k] - correction)
    return vals


def leading():
    """Differentiate lambda^2 - lambda = 2(exp(2z) - 1)/9 and the amplitude."""
    lam = [Q(1)]
    amplitude = [Q(1)]
    for k in range(1, ORDER + 1):
        cross = sum(comb(k, j) * lam[j] * lam[k - j] for j in range(1, k))
        lam.append(Q(2, 9) * 2**k - cross)
        prod = sum(
            2 * comb(k, j) * lam[j] * amplitude[k - j] for j in range(1, k + 1)
        )
        amplitude.append(Q(4, 9) + lam[k] - prod)
    return cumulants(lam), cumulants(amplitude)


def main():
    bulk, surface = leading()
    assert bulk[1] == Q(4, 9) and surface[1] == 0, "bulk mean"
    assert bulk[2] == Q(8, 27), "bulk variance"
    assert surface[2] == -Q(4, 81), "surface variance"
    count = 0
    for n in range(2, 16):
        line = cumulants(exact(n, False))
        ring = cumulants(exact(n, True))
        for k in range(1, min(ORDER, n - 1) + 1):
            assert ring[k] == n * bulk[k], "whole ring"
            assert line[k] == n * bulk[k] + surface[k], "interval boundary"
            count += 2
        if n <= ORDER:
            from math import factorial

            assert ring[n] - n * bulk[n] == factorial(n) * (-Q(4, 9)) ** n, "first wrap"
    print(count, "bulk and boundary cumulants, 11 first winding corrections")


if __name__ == "__main__":
    main()
