"""Exhaustive comparison of truthful and deviating profiles on finite metrics."""

from fractions import Fraction
from itertools import combinations, product
from math import lcm


def mechanism(profile, wt, d, k, lift, scale):
    # Solve weighted k-median exactly on this finite metric, then lift.
    domain = range(len(d))
    best = None
    for centers in combinations(domain, min(k, len(set(profile)))):
        users = [min(centers, key=d[x].__getitem__) for x in profile]
        loss = sum(w * d[x][j] for w, x, j in zip(wt, profile, users))
        if best is None or loss < best[0]:
            best = loss, users
    loss, users = best
    heights = {}
    for c in set(users):
        count = sum(w for w, j in zip(wt, users) if c == j)
        h = scale * loss * lift / count
        assert h.denominator == 1
        heights[c] = h.numerator
    travel = tuple(min(scale * d[x][j] + h for j, h in heights.items()) for x in domain)
    assert sum(w * travel[x] for w, x in zip(wt, profile)) <= scale * loss * (1 + k * lift)
    return travel


def all_profiles(d, weights, k, lift):
    scale = lcm(*range(1, sum(weights) + 1)) * lift.denominator
    A = 1 + k * lift
    single = max(A, (A + 1) / lift)
    group = A + (A + 1) / lift
    money = {
        s: mechanism(s, weights, d, k, lift, scale)
        for s in product(range(len(d)), repeat=len(weights))
    }
    pairs = 0
    maxsingle = Fraction(1)
    maxgroup = Fraction(1)
    for true, before in money.items():
        for fake, after in money.items():
            if true == fake:
                continue
            pairs += 1
            who = [i for i, (x, y) in enumerate(zip(true, fake)) if x != y]
            # A coalition of all changed reports must contain a member whose
            # multiplicative gain is bounded. Adding unchanged members cannot undo it.
            cap = single if len(who) == 1 else group
            assert any(
                before[true[i]] * cap.denominator <= after[true[i]] * cap.numerator for i in who
            )
            if all(before[true[i]] > after[true[i]] for i in who):
                gain = min(
                    Fraction(before[true[i]], after[true[i]]) for i in who if after[true[i]] > 0
                )
                if len(who) == 1:
                    maxsingle = max(maxsingle, gain)
                else:
                    maxgroup = max(maxgroup, gain)
    print(f"{k=}, lift {lift}, {pairs} changes, worst gains {maxsingle} singly, {maxgroup} jointly")


def main():
    points = [0, 1, 3, 4, 9]
    line = [[abs(x - y) for x in points] for y in points]
    cycle = [[min(abs(x - y), 5 - abs(x - y)) for x in range(5)] for y in range(5)]
    for k, lift in [(2, Fraction(1)), (3, Fraction(1, 6))]:
        all_profiles(line, (1, 1, 1, 1), k, lift)
        all_profiles(cycle, (1, 2, 3, 1), k, lift)
    # A stronger requirement protecting every member separately fails.
    three = [[abs(i - j) for i in range(3)] for j in range(3)]
    s = (0, 0, 0, 1, 2)
    y = (0, 0, 0, 0, 1)
    weights = (1,) * 5
    a = mechanism(s, weights, three, 2, Fraction(1), 60)
    b = mechanism(y, weights, three, 2, Fraction(1), 60)
    assert a[1:] == (30, 90) and b[1:] == (0, 60)
    print("Joint control: true costs 1/2,3/2 become 0,1. One individual gain is unbounded.")
    # A small lift changes the discontinuous optimal outcome at a tie.
    for q in (10, 100, 1000):
        xs = [0, 2, q + 1, 2 * q + 1]
        metric = [[abs(x - y) for y in xs] for x in xs]
        weights = (1, 1, 1, 1)
        a = mechanism((1, 2, 2, 3), weights, metric, 2, Fraction(1, q), 12 * q)
        b = mechanism((0, 2, 2, 3), weights, metric, 2, Fraction(1, q), 12 * q)
        ratio = Fraction(a[1], b[1])
        assert ratio == Fraction((q - 1) * (3 * q + 1), 9 * q)
        print(f"1/{q} lift, rate check", ratio)


if __name__ == "__main__":
    main()
