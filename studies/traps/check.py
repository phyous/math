"""Finite tests for target placement, Python 3.12 with no third-party modules."""

from collections import Counter
from itertools import combinations, product
from math import comb, cos, fsum, isqrt, pi


def neighbors(x, y):
    return [
        tuple(((i + a) % x) * y + ((j + b) % y) for a, b in [(1, 0), (-1, 0), (0, 1), (0, -1)])
        for i in range(x)
        for j in range(y)
    ]


def canon(x, y, sites):
    coords = [divmod(s, y) for s in sites]

    def code(i, j, a, b, c, d):
        return (a * (i - c) % x) * y + (b * (j - d) % y)

    choices = []
    for items in [coords, [(j, i) for i, j in coords]] if x == y else [coords]:
        for (c, d), a, b in product(items, (-1, 1), (-1, 1)):
            choices.append(tuple(sorted(code(i, j, a, b, c, d) for i, j in items)))
    return min(choices)


def sets(x, y, k):
    anchor = Counter(canon(x, y, (0,) + s) for s in combinations(range(1, x * y), k - 1))
    groups = {}
    for s, w in anchor.items():
        mult, r = divmod(w * x * y, k)
        assert r == 0
        groups[s] = mult
    assert sum(groups.values()) == comb(x * y, k)
    return groups


def kernel(x, y, order):
    # Eigenvalues of the generator, no inverses. The direct check solves
    # the killed equation on the full set of surviving sites.
    def entry(i, j):
        return fsum(
            max(0, 1 - (cos(2 * pi * b / y) + cos(2 * pi * a / x)) / 2) ** order
            * cos(2 * pi * (i * a / x + j * b / y))
            for a in range(x)
            for b in range(y)
        ) / (x * y)

    grid = [[entry(i, j) for j in range(y)] for i in range(x)]
    return [[grid[i // y - j // y][i % y - j % y] for i in range(x * y)] for j in range(x * y)]


def solve(a):
    # Positive definite matrix. Only the elimination pivots are needed
    # to evaluate 1^T inv(A) 1 by successively taking Schur complements.
    rhs = [1.0] * len(a)
    value = 0.0
    for i, row in enumerate(a):
        assert row[i] > 0
        v = 1.0 / row[i]
        value += rhs[i] ** 2 * v
        for j in range(i + 1, len(a)):
            k = a[j][i] * v
            rhs[j] -= rhs[i] * k
            for h in range(i + 1, j + 1):
                a[j][h] -= k * a[h][i]
    return value


def delay(M, sites, s, K=None, rates=None):
    n = len(M)
    keep = [i for i in range(n) if K is not None or i not in sites]
    a = [[M[i][j] for j in keep] for i in keep]
    for i, v in enumerate(keep):
        a[i][i] += s
        if v in sites:
            a[i][i] += rates[sites.index(v)] if rates is not None else K / len(sites)
    # z=mean discounted time before killing, hence w=1-s*z.
    z = solve(a) / n
    return z / (1 - s * z)


def nearest_and_discounts():
    x, y = 8, 4
    n = x * y
    reps = sets(x, y, 4)
    edge = neighbors(x, y)
    print(f"{x}×{y}, {len(reps)} classes, {sum(reps.values())} layouts")
    optimal = []
    late = []
    for sites in reps:
        covered = {v for i in sites for v in edge[i]}
        perfect = len(covered) == 16 and len({(i // y + i % y) % 2 for i in sites}) == 1
        if perfect:
            optimal.append(sites)
        stay = [int(i not in sites) for i in range(n)]
        exact = True
        for j in range(21):
            # all walks of length j counted over their initial vertices
            lower = n * 4**j * 3 ** ((j + 1) // 2) * (7 if j % 2 == 0 else 1)
            unit = 4 ** ((j + 1) // 2) * (8 if j % 2 == 0 else 1)
            assert sum(stay) * unit >= lower
            exact &= sum(stay) * unit == lower
            stay = [sum(stay[k] for k in edge[i]) if i not in sites else 0 for i in range(n)]
        if exact:
            late.append(sites)
    assert set(late) == set(optimal)
    print(
        "all integer survival counts through 20 steps, equality for",
        sum(reps[s] for s in optimal),
        "placements",
    )
    for power in (0.25, 0.5, 1.0):
        M = kernel(x, y, power)
        assert max(abs(sum(r)) for r in M) < 1e-13
        assert max(M[i][j] for i in range(n) for j in range(n) if i != j) < 1e-13
        for s, K in [(0.0, None), (0.25, None), (0.25, 16)]:
            bound = 6 / (1 + s) + 1 / (s + 2**power) + (n / K if K else 0.0)
            vals = [(delay(M, t, s, K), t) for t in reps]
            if K:
                uneven = delay(M, optimal[0], s, K, (1.0, 2.0, 4.0, 9.0))
                assert uneven > bound + 0.1
                print("same optimum sites, unequal rates", uneven)
            if s == 0.0:
                average = sum(v * reps[t] for v, t in vals) / sum(reps.values())
                print(
                    f"uniform random layout mean {average:.10g}, excess {100 * (average / bound - 1):.3f}%"
                )
            winners = [t for v, t in vals if abs(v - bound) < 1e-8]
            assert set(winners) == set(optimal)
            excess = min(v - bound for v, t in vals if t not in winners)
            assert excess > 1e-7
            print(
                f"power {power}, reset {s}, total rate {K or 'hard'}, min {bound:.10g}, next gap {excess:.6g}"
            )


SCALE = 10**25


class I:
    """Integer-scaled interval arithmetic with directed endpoint rounding."""

    __slots__ = ("a", "b")

    def __init__(self, a, b):
        self.a = a
        self.b = b
        assert a <= b

    def __add__(self, d):
        return I(self.a + d.a, self.b + d.b)

    def __neg__(self):
        return I(-self.b, -self.a)

    def __sub__(self, d):
        return self + -d

    def __mul__(self, d):
        z = (self.a * d.a, self.a * d.b, self.b * d.a, self.b * d.b)
        return I(min(z) // SCALE, -(-max(z) // SCALE))

    def inv(self):
        assert self.a > 0
        return I(SCALE**2 // self.b, -(-(SCALE**2) // self.a))

    def root(self):
        assert self.a > 0
        return I(isqrt(SCALE * self.a), 1 + isqrt(SCALE * self.b))

    def center(self):
        assert self.b - self.a < 10**10
        return (self.a + self.b) / (2 * SCALE)


def q(n):
    return I(n * SCALE, n * SCALE)


def det(M):
    if len(M) == 1:
        return M[0][0]
    out = q(0)
    for j, z in enumerate(M[0]):
        minor = [r[:j] + r[j + 1 :] for r in M[1:]]
        v = z * det(minor)
        out = out - v if j % 2 else out + v
    return out


def exact_five():
    # Exact comparison using the Green form instead of the killed equation.
    reps = sets(5, 5, 4)
    print(f"5×5, {len(reps)} classes, {sum(reps.values())} layouts")
    c1 = (q(5).root() - q(1)) * q(4).inv()
    cos5 = [q(1), c1, -c1 - q(2).inv(), -c1 - q(2).inv(), c1]
    means = {}
    for power in (0.5, 1.0):
        grid = [q(0) for _ in range(25)]
        for i, j in product(range(5), repeat=2):
            if (i, j) == (0, 0):
                continue
            u = q(1) - (cos5[i] + cos5[j]) * q(2).inv()
            v = (u.root() if power == 0.5 else u).inv()
            for h in range(25):
                grid[h] = grid[h] + v * cos5[((h // 5) * i + (h % 5) * j) % 5]
        out = {}
        direct = kernel(5, 5, power)
        for s in reps:
            M = [[grid[5 * ((i // 5 - j // 5) % 5) + (i - j) % 5] for j in s] for i in s]
            large = [r + [q(1)] for r in M] + [[q(1)] * len(s) + [q(0)]]
            out[s] = det(M) * (-det(large)).inv()
            assert abs(out[s].center() - delay(direct, s, 0.0)) < 1e-10
        best = min(out, key=lambda t: out[t].a)
        assert out[best].b < min(v.a for t, v in out.items() if t != best)
        means[power] = out, best
        print(
            f"exp {power}, best {best}, multiplicity {reps[best]}, mean {out[best].center():.12f}"
        )
    half, t = means[0.5]
    full, u = means[1.0]
    assert t != u
    print(f"crossed means at 1/2 and 1: {half[u].center():.12f} {full[t].center():.12f}")


if __name__ == "__main__":
    assert __debug__
    nearest_and_discounts()
    exact_five()
