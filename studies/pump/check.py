"""Enumerate fixed binary menus and simulate switched Markov motion. Python 3.12."""

from itertools import combinations, product
from math import exp


def rank(rows):
    # Rational rank via integer elimination.
    piv = {}
    for row in rows:
        v = list(row)
        for i, x in enumerate(v):
            if not x:
                continue
            if i not in piv:
                piv[i] = v
                break
            other = piv[i]
            for j in range(i, len(v)):
                v[j] = other[i] * v[j] - x * other[j]
        # A zero row adds nothing.
    return len(piv)


def forest_rank(n, edges):
    groups = list(range(n))
    for i, j in edges:
        a, b = groups[i], groups[j]
        groups = [a if z == b else z for z in groups]
    return n - len(set(groups))


def rows(n, edges, g):
    return [[k * ((i == a) - (i == b)) for (a, b), k in zip(edges, g)] for i in range(n - 1)]


def subsets(E):
    for i in range(len(E) + 1):
        yield from combinations(E, i)


def formula(n, edges, fixed, stages):
    free = tuple(e for e in edges if e not in fixed)
    return min(
        len(free) - len(X) + forest_rank(n, fixed + X) + (stages - 1) * forest_rank(n, X)
        for X in subsets(free)
    )


def exhaustive():
    instances = 0
    menus = 0
    for n in range(2, 5):
        for E in subsets(tuple(combinations(range(n), 2))):
            if forest_rank(n, E) != n - 1:
                continue
            for fixed in subsets(E):
                free = tuple(e for e in E if e not in fixed)
                for m in range(1, 5):
                    best = 0
                    for labels in product(range(m), repeat=len(free)):
                        choice = dict(zip(free, labels))
                        stack = []
                        for phase in range(m):
                            conductance = [
                                1 + int(phase != 0 and choice.get(e) == phase) for e in E
                            ]
                            stack.extend(rows(n, E, conductance))
                        best = max(best, rank(stack))
                        menus += 1
                    assert best == formula(n, E, fixed, m)
                    instances += 1
    print("connected instances", instances, "binary menus", menus, "exact rank agreement")


def robust():
    E = tuple(combinations(range(4), 2))
    star = tuple(e for e in E if 0 in e)
    assert [formula(4, E, (), m) - 3 for m in (1, 2, 3)] == [0, 3, 3]
    assert [formula(4, E, star, m) - 3 for m in (1, 2, 3)] == [0, 2, 3]
    # Baseline 100, t=k/10, k=1..6. Fixed star, two boosted forest groups.
    stages = []
    for k in range(1, 7):
        g = [100, 100, 100, 100 + 10 * k, 100 + 10 * k, 100 + k * k]
        stages.append(rows(4, E, g))
    for subset in combinations(stages, 3):
        assert rank([row for stage in subset for row in stage]) == 6
    print("four-state star frozen, all 20 three-setting survivors span 3 currents")


def evolve(p, edges, g, energies, dt):
    # Uniformize the joint state-and-current evolution. 'energies' stores
    # exp(E_i), the site multiplier in both directions out of i.
    rates = [0.0] * len(p)
    for (i, j), a in zip(edges, g):
        rates[i] += a * energies[i]
        rates[j] += a * energies[j]
    w = max(rates)
    assert w * dt < 15
    j = [0.0] * len(edges)
    state = p.copy()
    acc_p = [0.0] * len(p)
    acc_j = [0.0] * len(edges)
    prob = exp(-w * dt)
    for k in range(120):
        for i, q in enumerate(state):
            acc_p[i] += prob * q
        for i, q in enumerate(j):
            acc_j[i] += prob * q
        new = state.copy()
        for z, ((i, h), a) in enumerate(zip(edges, g)):
            net = a * (energies[i] * state[i] - energies[h] * state[h]) / w
            j[z] += net
            new[i] -= net
            new[h] += net
        state = new
        prob *= w * dt / (k + 1)
    assert abs(sum(acc_p) - 1) < 1.0e-10
    return acc_p, acc_j


def cycle(n, edges, settings):
    p = [1 / n] * n
    for _ in range(1000):
        start = p
        flux = [0.0] * len(edges)
        track = []
        for g, d, t in settings:
            p, j = evolve(p, edges, g, d, t)
            track.append(p)
            flux = [a + b for a, b in zip(flux, j)]
        if max(abs(x - y) for x, y in zip(start, p)) < 1.0e-14:
            return track, flux
    raise AssertionError("periodic state did not converge")


def direct_tests():
    tri = [(0, 1), (1, 2), (2, 0)]
    vals = []
    for h in (1, 0.5, 0.125, 0.01, 0.0001):
        (p1, p0), flux = cycle(3, tri, [([1, 1, 1], [1, h, 1], 4), ([2, 1, 1], [h, 1, 1], 3)])
        d = [x - y for x, y in zip(p0, p1)]
        expected = (d[1] - d[0]) / 15
        assert max(abs(x - expected) for x in flux) < 1.0e-12
        assert abs(expected) < 2 / 15
        vals.append(round(expected, 8))
    print("triangle, two-stage loop currents", vals, "bound", 2 / 15)
    E = tuple(combinations(range(4), 2))
    # Test response of currents on the three chords, which completely
    # determine a divergence-free current when the star is a tree.
    for menu, expected in [
        ([[1] * 6, [1, 1, 1, 2, 2, 1]], 2),
        ([[1] * 6, [1, 1, 1, 2, 2, 1], [1, 1, 1, 1, 1, 2]], 3),
        ([[1] * 6, [2, 1, 1, 2, 1, 2]], 3),
    ]:
        vectors = []
        for phase in range(1, len(menu)):
            for site in range(3):
                schedule = [
                    (g, [1 + int(t == phase and i == site) for i in range(4)], 0.65)
                    for t, g in enumerate(menu)
                ]
                _, j = cycle(4, E, schedule)
                vectors.append(j[3:])

        def minor(x, y, z):
            return sum(
                x[i] * (y[(i + 1) % 3] * z[(i + 2) % 3] - y[(i + 2) % 3] * z[(i + 1) % 3])
                for i in range(3)
            )

        area = max(abs(x[0] * y[1] - x[1] * y[0]) for x, y in combinations(vectors, 2))
        volume = max(abs(minor(*triple)) for triple in combinations(vectors, 3))
        assert area > 1.0e-8
        assert volume < 1.0e-14 if expected == 2 else volume > 1.0e-9
        print("directions", expected, "largest three-current determinant", f"{volume:.4g}")


if __name__ == "__main__":
    assert __debug__
    exhaustive()
    robust()
    direct_tests()
