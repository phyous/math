"""Exact route ranks, time-varying losses and a resonant dark state.
Python 3.12, no third-party packages.
"""

from cmath import exp
from functools import cache
from itertools import combinations, product
from math import cos, isqrt, pi, sin


@cache
def cyclo(n):
    z = [-1] + [0] * (n - 1) + [1]
    for d in range(1, n):
        if n % d:
            continue
        q = cyclo(d)
        p = [0] * (len(z) - len(q) + 1)
        for i in range(len(p) - 1, -1, -1):
            p[i] = z[i + len(q) - 1]
            for j, c in enumerate(q):
                z[i + j] -= p[i] * c
        assert not any(z)
        z = p
    return tuple(z)


def group(n):
    # Compare energies as exact elements of Q[Z]/Phi_n(Z).
    q = cyclo(n)
    energy = []
    for j in range(n):
        p = [0] * n
        p[j] += 1
        p[-j] += 1
        for i in range(n - len(q), -1, -1):
            u = p[i + len(q) - 1]
            for k, c in enumerate(q):
                p[i + k] -= u * c
        energy.append(p[: len(q) - 1])
    d = {}
    for i, j in product(range(n), repeat=2):
        e = tuple(a + b for a, b in zip(energy[i], energy[j]))
        d.setdefault(e, []).append((i, j))
    return d


def ladder(w):
    return [(i, 0) for i in range(w)] + [(i, 1) for i in reversed(range(w))]


def route(n, r):
    if n % 2:
        assert r in (1, 2)
        if n == 3:
            return ladder(3) if r == 2 else [(0, 0), (1, 0), (2, 0), (2, 1), (0, 1)]
        if n == 5 and r == 2:
            return [(0, 0), (1, 0), (2, 0), (3, 0), (3, 1), (3, 2), (4, 2), (0, 2), (0, 1)]
        return ladder(3 + r)
    if r == 1:
        return ladder(n - 1)
    if n == 4 and r % 2:
        return ladder(3) + ladder(4) * (r // 2)
    return [(x, y % n) for x in range(n) for y in (range(r) if x % 2 == 0 else reversed(range(r)))]


def root(n):
    # Send the primitive n-th root to another primitive root in a finite
    # field. A nonzero minor there certifies a nonzero complex minor.
    for p in range((0 if n < 11 else 1000 // n) * n + n + 1, 5001, n):
        if any(p % a == 0 for a in range(2, isqrt(p) + 1)):
            continue
        for w in range(2, p):
            if pow(w, n, p) == 1 and all(pow(w, d, p) != 1 for d in range(1, n)):
                assert sum(c * pow(w, i, p) for i, c in enumerate(cyclo(n))) % p == 0
                return p, w
    raise ValueError


def rank(rows, p):
    basis = {}
    for row in rows:
        v = row[:]
        for i, a in enumerate(v):
            if a:
                if i not in basis:
                    inv = pow(a, -1, p)
                    basis[i] = [b * inv % p for b in v]
                    break
                for k in range(i, len(v)):
                    v[k] = (v[k] - a * basis[i][k]) % p
    return len(basis)


def audit(n, r):
    seq = route(n, r)
    for (x, y), (i, j) in zip(seq, seq[1:] + seq[:1]):
        assert ((x - i) % n, (y - j) % n) in ((1, 0), (n - 1, 0), (0, 1), (0, n - 1))
    blocks = group(n)
    top = max(map(len, blocks.values()))
    assert top == (4 if n == 3 else 8 if n % 2 else 2 * n - 2)
    p, w = root(n)
    arrays = [
        [[pow(w, (x * a + y * b) % n, p) for a, b in star] for x, y in seq]
        for star in blocks.values()
    ]
    losses = 0
    for remove in combinations(range(len(seq)), r - 1):
        keep = [i for i in range(len(seq)) if i not in remove]
        for M in arrays:
            assert rank((M[i] for i in keep), p) == len(M[0]), (n, r, p, w, remove)
        losses += 1
    print(
        f"n={n} losses={r - 1} period={len(seq)} prime={p} root={w} masks={losses} energies={len(blocks)}"
    )
    return losses, losses * len(blocks)


def move(n, lag):
    coords = list(product(range(n), repeat=2))
    # Real-space unitary propagator, independent of rank tests.
    weights = [exp(-2j * lag * (cos(2 * pi * x / n) + cos(2 * pi * y / n))) for x, y in coords]
    ker = {}
    for i, j in coords:
        ker[i, j] = (
            sum(w * exp(2j * pi * (x * i + y * j) / n) for (x, y), w in zip(coords, weights)) / n**2
        )
    matrix = [[ker[(i - x) % n, (j - y) % n] for i, j in coords] for x, y in coords]
    return lambda u: [sum(a * b for a, b in zip(u, row)) for row in matrix]


def norm(u):
    return sum(abs(a) ** 2 for a in u)


def resonant(n):
    # At lag pi/2 all energies 0,±4 give the same phase.
    result = []
    for x, y in product(range(n), repeat=2):
        a = 0j
        for k in range(n):
            t = pi - 2 * pi * k / n
            v = (1 + (-1) ** y) / 2 if k in (0, n // 2) else sin((1 - y) * t) / sin(t)
            a += v * exp(2j * pi * k * x / n) / n
        result.append(a)
    assert all(abs(result[x * n + y] - int(x == y == 0)) < 1e-12 for x, y in route(n, 2))
    return [v / norm(result) ** 0.5 for v in result]


def probe():
    n = 6
    seq = route(n, 2)

    def run(lag, dynamic):
        unit = move(n, lag)
        u = resonant(n)
        for j in range(240):
            skip = j % len(seq) if dynamic else 0
            for i, (x, y) in enumerate(seq):
                u = unit(u)
                if i != skip:
                    u[x * n + y] = 0j
        print(
            f"lag {lag:.9g}, varying omission {dynamic}, survival after 240 periods {norm(u):.9g}"
        )
        return norm(u)

    assert abs(run(pi / 2, False) - 1) < 1e-10
    assert run(1, False) < 0.4
    assert run(1, True) < 0.4


def main():
    assert __debug__
    m = t = 0
    for n in range(3, 17):
        for r in range(1, 4 if n in (4, 6, 8) else 3):
            a, b = audit(n, r)
            m += a
            t += b
    print(f"checked {m} masks and {t} eigenspace restrictions")
    probe()


if __name__ == "__main__":
    main()
