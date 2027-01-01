"""Compare all greedy tie breaks to all assignments, in integer time ticks."""

from fractions import Fraction
from itertools import combinations_with_replacement, permutations, product
from math import lcm


def guarantee(a, b):
    assert a >= b > 0 and 3 * (a - b) ** 2 <= b * b, "LPT approximation guarantee"


def chain():
    # Witness with m+1 jobs. An explicit unit-time schedule fills all machines.
    for m in (3, 6, 12, 24, 64):
        speeds = [Fraction(2)] + [2 - Fraction(2, 3) ** k for k in range(m - 1, 0, -1)]
        jobs = speeds[1:] + [Fraction(1), Fraction(1)]
        assert sum(jobs) == sum(speeds) and jobs == sorted(jobs, reverse=True)
        assert jobs[:-2] == speeds[1:] and sum(jobs[-2:]) == speeds[0]
        loads = [Fraction()] * m
        for j, x in enumerate(jobs):
            finish = [(w + x) / v for w, v in zip(loads, speeds)]
            best = min(finish)
            if j < m:
                assert finish.index(best) == j and finish.count(best) == 1
            loads[finish.index(best)] += x
        ratio = max(w / v for w, v in zip(loads, speeds))
        guarantee(ratio, 1)
        assert ratio == Fraction(3, 2) - Fraction(2, 3) ** (m - 1) / 2, "chain ratio"
    print("Largest chain ratio", float(ratio), "machines", m)


def charges():
    # Rational grid on either side of each threshold. Use square comparisons
    # for positive radicals. Test (4) and the regular branch of (8).
    F = Fraction
    for j in range(137, 151):
        z = F(j, 100)
        d = F(3, 2) - z
        for i in range(j, 800):
            x = F(i, 100)
            n = int(x)
            if x < 2:
                w = F(3, 2) if x < z + F(1, 2) else F(2)
            else:
                w = n + F((x - n + 1) ** 2 >= 3, 2)
            assert w - d <= x, "maximum overcharge"
            assert (2 * x - w) ** 2 <= 3 * w * w, "maximum length per charge"
        for q, e in product(range(1, 19), range(3)):
            if q + e < 3:
                continue
            k = F(3 * q + e - 1, 2)
            b = q * z + F(e, 2)
            # aB - h(K-1) - z - 1 = u + v sqrt(3).
            u = b - (k - 1) / 2 - z - 1
            v = b / 3 - (k - 1) / 2
            assert (u >= 0 and (v >= 0 or u * u >= 3 * v * v)) or (
                u < 0 and v >= 0 and 3 * v * v >= u * u
            ), "regular charge comparison"
    print("Charge grid passed")


def compare(sizes, speeds, active):
    """Machine i becomes eligible at job active[i] and stays eligible."""
    ticks = lcm(*speeds)
    choices = [
        [(i, x * (ticks // v)) for i, v in enumerate(speeds) if active[i] <= j]
        for j, x in enumerate(sizes)
    ]

    # One explicit assignment corresponds to one state trajectory.
    def extend(states, jobs, greedy):
        result = set()
        for t in states:
            if greedy:
                best = min(t[i] + w for i, w in jobs)
            for i, w in jobs:
                if not greedy or t[i] + w == best:
                    result.add(t[:i] + (t[i] + w,) + t[i + 1 :])
        return result

    opt = lpt = {(0,) * len(speeds)}
    for js in choices:
        opt = extend(opt, js, False)
        lpt = extend(lpt, js, True)
    assert lpt <= opt
    a, b = max(map(max, lpt)), min(map(max, opt))
    # (a/b - 1) <= 1/sqrt(3), with a >= b > 0
    guarantee(a, b)
    return Fraction(a, b), len(lpt) > 1, min(map(max, lpt)) < a


def scan():
    groups = {k: [0, 0, 0, Fraction(), None] for k in ("common", "range", "order")}
    for n in range(1, 6):
        for increasing in combinations_with_replacement((2, 3, 4, 5), n):
            jobs = increasing[::-1]
            for speeds in [
                (2, 2, 2),
                (2, 2, 3),
                (3, 2, 2),
                (3, 3, 5),
                *permutations((2, 3, 5)),
                *permutations((1, 2, 4)),
                (2, 2, 4),
                (3, 4, 6),
                (3, 3, 6),
            ]:
                for r, s in product(range(n), repeat=2):
                    schedule = (0, r, s)
                    if r == s == 0:
                        group = "common"
                    elif all(j == 0 or jobs[j] < jobs[j - 1] for j in (r, s)):
                        group = "range"
                    else:
                        group = "order"
                    x, many, matters = compare(jobs, speeds, schedule)
                    g = groups[group]
                    g[0] += 1
                    g[1] += many
                    g[2] += matters
                    if x > g[3]:
                        g[3] = x
                        g[4] = (jobs, speeds, schedule)
    for name, (count, ties, sensitive, ratio, example) in groups.items():
        print(
            name,
            count,
            "instances,",
            ties,
            "multiple LPT loads,",
            sensitive,
            "different makespans. Max ratio",
            ratio,
            "at",
            example,
        )
        assert count and ties and ratio > 1


def controls():
    # Dropping the nesting hypothesis can make the ratio approach two.
    # Only the second job is restricted to the fast machine.
    x, y = 101, 100
    fast, slow = 101, 100
    assert Fraction(x, fast) < Fraction(x, slow)
    greedy = Fraction(x + y, fast)
    optimum = min(greedy, max(Fraction(x, slow), Fraction(y, fast)))
    assert greedy / optimum > Fraction(19, 10)
    print("Non-nested example, forced tie-free ratio", greedy / optimum)

    # At a sharp *local* comparison, departing from the exact bound
    # can reverse the inequality. Upper and lower rational brackets on sqrt(3).
    for q in (10**4, 10**8, 10**12):
        from math import isqrt

        p = isqrt(3 * q * q)
        a = Fraction(p, q)
        b = a + Fraction(1, q)
        assert a * a < 3 < b * b
        # One greedy job of weight 2 and length just below 1+sqrt(3).
        x = 1 + a
        # Two optimal jobs of combined weight 5/2 and lengths 1,h.
        h0, h1 = (1 + a) / 2, (1 + b) / 2
        assert 2 < x < 1 + b
        assert 3 * (x + 1 - (1 + h0)) ** 2 < (1 + h0) ** 2
        assert (x + 1) / (1 + h1) > 1 + 1 / a - Fraction(3, q)
    print("Local comparison approached within 3e-12. No global tightness claim.")


if __name__ == "__main__":
    chain()
    charges()
    scan()
    controls()
