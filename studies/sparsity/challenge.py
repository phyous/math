"""Check the cycle examples by factoring the product on the *missing* edges.

The inputs are m and a prime power q. No field elements need be generated
for the formula. An additional small-field comparison uses elimination.
"""

from collections import Counter
from itertools import product
from math import comb, prod


def ranks(m, q):
    counts = [1] + [0] * m
    supports = 1
    for r in range(1, m + 1):
        for k in range(r, m + 1):
            for odd in range(r + 1):
                size = 2 * k - odd
                if 2 * m - size < r:
                    continue
                # Mark a run start; divide out r choices of the mark.
                num = (
                    2
                    * m
                    * comb(r, odd)
                    * comb(k - 1, r - 1)
                    * comb(2 * m - size - 1, r - 1)
                )
                n, rem = divmod(num, r)
                assert rem == 0
                supports += n
                counts[k] += n * (q - 1) ** size
    assert supports + 1 == 2 ** (2 * m)
    # The full cycle has two determinant terms. Fixing all but one
    # entry, exactly one nonzero value cancels them, even for q=2.
    counts[m - 1] += (q - 1) ** (2 * m - 1)
    counts[m] += (q - 2) * (q - 1) ** (2 * m - 1)
    assert sum(counts) == q ** (2 * m)
    return counts


def direct(m, p):
    out = Counter()
    for coeff in product(range(p), repeat=2 * m):
        pivots = {}
        for j in range(m):
            v = [0] * m
            v[j], v[(j + 1) % m] = coeff[2 * j : 2 * j + 2]
            for col, c in enumerate(v):
                if not c:
                    continue
                if col not in pivots:
                    pivots[col] = [z * pow(c, -1, p) % p for z in v]
                    break
                for i in range(col, m):
                    v[i] = (v[i] - c * pivots[col][i]) % p
        out[len(pivots)] += 1
    return [out[i] for i in range(m + 1)]


def gaussian(n, d, q):
    a, b = 1, 1
    for j in range(d):
        a *= q ** (n - j) - 1
        b *= q ** (d - j) - 1
    t, s = divmod(a, b)
    assert s == 0
    return t


def solutions(m, q, d):
    a = ranks(m, q)
    ans = 0
    for t in range(min(d, m) + 1):
        # Count U by its t-dimensional image containing im C.
        choices = sum(a[k] * gaussian(m - k, t - k, q) for k in range(t + 1))
        onto = prod(q**d - q**j for j in range(t))
        lifts = q ** (m * (d - t))
        ans += choices * onto * lifts
    return ans


if __name__ == "__main__":
    for p, last in ((2, 8), (3, 4), (5, 3)):
        for m in range(3, last + 1):
            assert ranks(m, p) == direct(m, p), "finite-field rank distribution"
            print(m, p, p ** (2 * m), "cycle matrices by elimination")
    small = {
        (4, 3): 170106561,
        (5, 3): 8261853701121,
        (6, 2): 2386162610176,
        (6, 3): 4426766513329212801,
        (7, 2): 68506670644461568,
    }
    for (m, q), n in small.items():
        assert solutions(m, q, m - 1) == n, "solution count from a separate method"
    # A large prime power separates the predicted leading term cleanly.
    # These are checks at one field size, not asymptotic proofs.
    q = 2**64
    for m in range(3, 31):
        excess = max(0, (m + 1) ** 2 // 4 - 2 * m)
        n = solutions(m, q, m - 1)
        lead = 1 if m < 6 else 3 if m == 6 else 1 + int(m % 2 == 0)
        scale = q ** (m * m + excess)
        assert abs(n - lead * scale) * 10**10 < scale, "cycle growth"
        print(m, excess, lead, "excess and apparent leading coefficient")
