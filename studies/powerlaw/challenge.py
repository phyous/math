"""Independent constructions checking the length registers and the narrower flow."""

from fractions import Fraction as F
from collections import Counter

PERIOD = 5
WIDTH = 4


def close_registers():
    # Translation-ergodic periodic word with a random initial phase.
    # The input length i and recovered j range over one full period.
    # Reading a boundary site determines the phase, and reading both
    # boundaries fixes the other length exactly.
    p, q = PERIOD, WIDTH
    lengths = list(range(23, 23 + p))
    registry, input_pair, target_pair = Counter(), Counter(), Counter()
    output, original, desired = Counter(), Counter(), Counter()

    def word(start, size):
        return tuple((start + i) % p for i in range(size))

    for t in lengths:
        for phase in range(p):
            u = word(phase, 2 * q + t)
            # Input B- E- D_i E+ B+, target E+ B+ C_j B- E-.
            input_pair[u[:q], u[-q:]] += 1
            target_pair[u[-q:], u[:q]] += 1
            desired[t, u] += 1
    assert input_pair == target_pair, "length averaging"
    for i in lengths:
        for phase in range(p):
            u = word(phase, 2 * q + i)
            plus, minus = u[-q:], u[:q]
            next_phase = (plus[-1] + 1) % p
            j = next(j for j in lengths if (next_phase + j) % p == minus[0])
            v = plus + word(next_phase, j) + minus
            ring = u + word(next_phase, j)
            assert all((a + 1) % p == b for a, b in zip(ring, ring[1:] + ring[:1])), (
                "cyclic seam"
            )
            registry[i, j] += 1
            output[j, v] += 1
            original[i, u] += 1
    assert output == desired == original and len(registry) == p, "conditional length law"

    # For variable lengths, independent draws would almost always fail.
    failed = sum((i + j + 2 * q) % p != 0 for i in lengths for j in lengths)
    assert failed == p * (p - 1), "unconditioned comparison"
    print("compatible length pairs", len(registry), "of", p**2)


def filter_factorization():
    energies = (0, 40, 41, 42, 44, 45, 47, 100)
    n, m = len(energies), 5
    # An explicitly trace preserving operation. Its Kraus masks project
    # onto integer energies in [a,a+m), with common amplitude 1/sqrt(m).
    response = [[F(0)] * n for _ in range(n)]
    for a in range(1 - m, 1 + max(energies)):
        I = [i for i, e in enumerate(energies) if a <= e < a + m]
        for i in I:
            for j in I:
                response[i][j] += F(1, m)
    for i, x in enumerate(energies):
        for j, y in enumerate(energies):
            u = abs(x - y)
            assert response[i][j] == max(0, 1 - F(u, m))
            if i == j:
                assert response[i][j] == 1, "diagonal preserved"
            if u > 5:
                assert response[i][j] == 0, "bandwidth"
            narrow = int(u <= 2)
            compensation = F(m, m - u) if narrow else 0
            assert response[i][j] * compensation == narrow, "compensated filter"
    print("narrow filter factors on all", n * n, "matrix units")


if __name__ == "__main__":
    close_registers()
    filter_factorization()
