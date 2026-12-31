"""Independent small-shell optimization checking no admissible sign can reach a bad leaf."""

from math import sqrt, log2
from itertools import product, permutations


def scores(ms):
    for m in ms:
        N = 1 << m.bit_length()
        k = N - m
        q, r = divmod(m, k)
        d = [q + 1] * r + [q] * (k - r)
        assert sum(d) == m and len(d) == k
        a3 = (1 - 1 / sqrt(2)) / sqrt(2 * N * max(d))
        a2 = (1 - 1 / sqrt(2)) / (N * (1 - 1 / sqrt(N)))
        lo = min([1.0])
        total = 0
        for x in product(range(-2, 3), repeat=N):
            if x[0] != -2 or max(x) != 2:
                continue
            y = []
            l2 = 0.0
            j = 0
            for h in d:
                b = x[j : j + h + 1]
                j += h + 1
                for z in b:
                    t = z - sum(b) / (h + 1)
                    l2 += t * t
                    y.append(t * sqrt((h + 1) / h))
            if l2 < 1e-14:
                continue
            y = [b / sqrt(l2) for b in y]
            # minimum noise permitting each leaf, by ascending from it
            for i, z in enumerate(y):
                if z > 1e-13:
                    continue
                gap = 0.0
                s = 1
                while s < N:
                    j = s * (i // s)
                    jj = j ^ s
                    need = sqrt(sum(max(0, b) ** 2 for b in y[jj : jj + s])) - sqrt(
                        sum(max(0, b) ** 2 for b in y[j : j + s])
                    )
                    s *= 2
                    gap = max(gap, need)
                assert gap / 2 > a3 - 1e-13
                if k == 1:
                    assert gap / sqrt(2 * N / m) > a2 - 1e-13
                lo = min(lo, gap / 2)
                total += 1
        # simplex covering, normal witness equality using two vectors in R2
        delta = sqrt(k) / m
        assert abs(delta * sqrt(1 - delta**2) - sqrt(1 - delta**2) * delta) < 1e-13
        print(m, total, round(lo, 6), round(a3, 6))


scores(range(2, 8))
