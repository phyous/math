"""Independent finite checks for the angular cancellation and correction formulas."""

from fractions import Fraction as F
from itertools import product
from random import Random


def adj(x):
    return x.conjugate()


def inner(u, v):
    return sum(adj(a) * b for a, b in zip(u, v))


def phase_moments():
    rng = Random(57)
    runs = 0
    for d in (2, 3, 6):
        for k in (2, 3, 4):
            for _ in range(3):
                # Unnormalized vectors absorb all fixed radii.
                V = [
                    [
                        complex(rng.randrange(-1, 2), rng.randrange(-1, 2))
                        for _ in range(d)
                    ]
                    for _ in range(k)
                ]
                diag = sum(inner(v, v) for v in V)
                s, t = 0, 0
                second = [[0] * d for _ in range(d)]
                mixed = [[0] * d for _ in range(d)]
                for z in product((1, -1, 1j, -1j), repeat=k):
                    W = [sum(f * v[a] for f, v in zip(z, V)) for a in range(d)]
                    h = inner(W, W) - diag
                    s += h
                    t += h * h
                    for a, b in product(range(d), repeat=2):
                        second[a][b] += W[a] * adj(W[b])
                        mixed[a][b] += h * W[a] * adj(W[b])
                assert s == 0
                pairs = [
                    (u, v) for i, u in enumerate(V) for j, v in enumerate(V) if i != j
                ]
                den = 4**k
                assert t == den * sum(inner(u, v) * inner(v, u) for u, v in pairs)
                for a, b in product(range(d), repeat=2):
                    assert second[a][b] == den * sum(u[a] * adj(u[b]) for u in V)
                    assert mixed[a][b] == den * sum(
                        u[a] * inner(u, v) * adj(v[b]) for u, v in pairs
                    )
                runs += den
    return runs


def repair():
    # Matrices are I+diag(x,-x). Both coordinates tested by |x|<=1.
    X = list(product((-1, 1), repeat=10))
    eta = F(1, 5)
    terms = {x: F(sum(x) + 1, 128) for x in X}
    assert max(map(abs, terms.values())) <= 1
    avg = sum(terms.values()) / len(X)

    def condition(values, j, s):
        return 2 * sum(values[x] for x in X if x[j] == s) / len(X)

    e = {(j, s): condition(terms, j, s) - avg for j in range(10) for s in (-1, 1)}
    s = {x: -(1 - eta) * sum(e[j, t] for j, t in enumerate(x)) for x in X}
    clip = {x: (a if 2 * a * a > (eta / 4) ** 2 else F(0)) for x, a in s.items()}
    assert any(clip.values()) and not all(clip.values())
    d0 = sum(clip.values()) / len(X)
    c = {(j, t): condition(clip, j, t) - d0 for j in range(10) for t in (-1, 1)}
    final = {
        x: (1 - eta) * (terms[x] - avg)
        + s[x]
        - clip[x]
        + d0
        + sum(c[j, t] for j, t in enumerate(x))
        for x in X
    }
    assert all(abs(z) <= 1 for z in final.values())
    for j, t in c:
        assert condition(final, j, t) == 0
    return len(X), sum(z != 0 for z in clip.values())


if __name__ == "__main__":
    print("Independent exact phase tuples", phase_moments())
    print("Parent outcomes, nonzero clipped corrections", repair())
