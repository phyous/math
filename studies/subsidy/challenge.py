"""Exact full-tree test of the proxy coupling, including compensated losses.

The test auctions use descending offers for a single seat. On accepting, a
bidder receives free service. When a bidder waits and never receives service
the seller pays that bidder the last rejected offer. Ties can go either way.
We enumerate both ways of drawing the clock's proxies, retaining the joint
law of each complete simulated profile and the actual winner's value.
"""

from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations, product
from math import prod

n = 3
q, L, J = 8, 1, 2
epsilon = F(1, 4)
a = F(1, q)
M = L * q**4
rho = a / M
V = (0, F(1, M), (1 + epsilon / J) / M, 1, 1 + epsilon / J)
support = tuple(range(len(V)))
profiles = tuple(product(support, repeat=n))


def put(t, i, v):
    return t[:i] + (v,) + t[i + 1 :]


def charge(welfare, actual, transfers, theta):
    loss = max(epsilon, (1 + epsilon) / (J * a))
    C = 2 * J * (1 + epsilon) / (epsilon * (1 - a))
    assert welfare <= (1 + loss) * actual + C * theta * transfers, "compensation needed at a possible-winner split"
    return (1 + loss) * actual


def paid_option(theta):
    """OSP gate for which dropping compensation from the bound fails.

    Bidder A may take free service or defer. On deferring, an excluded
    bidder reports a value. If that report is at least 1, give A free
    service. Otherwise pay A one unit and serve nobody. Hence types
    >=1 take service, lower types defer. The reporter has zero utility.
    The cheapest possible winner has type 0. The simulated final offer
    is 1/M, so the proxy and the actual type agree only on positivity.
    """
    mass = (1 - theta,) + (theta * (1 - rho) / J,) * 2 + (theta * rho / J,) * 2
    virtual = actual = receipts = F(0)
    total = F(0)
    for i, j, k in product(support, repeat=3):
        if bool(i) != bool(k):
            continue
        # i = virtual first type, j = excluded report, k = actual first type
        weight = mass[i]*mass[j]*mass[k]/(theta if i else 1-theta)
        total += weight
        if V[i] >= 1 or V[j] >= 1:
            virtual += weight*V[i]
            if k:
                actual += weight*V[k]
        else:
            receipts += weight
    assert total == 1 and receipts == (1-theta*rho)**2
    without = charge(virtual, actual, receipts, theta)
    assert virtual > 100*without, "gate must test an active compensation term"
    return virtual/without


def compare(sequence, theta):
    mass = (1 - theta,) + (theta * (1 - rho) / J,) * 2 + (theta * rho / J,) * 2

    def play(z, step=0):
        last = [0] * n
        for i, threshold, strict in sequence[step:]:
            if z[i] > threshold or (z[i] == threshold and not strict):
                last[i] = 0
                return i, sum(last)
            last[i] = V[threshold]
        return -1, sum(last)

    @lru_cache(None)
    def test(step, rectangle):
        i, threshold, strict = sequence[step]
        possible = {z[i] for z in product(*rectangle) if play(z, step)[0] == i}
        if not possible:
            return len(V), True
        s = min(possible)
        assert possible == {j for j in rectangle[i] if j >= s}
        split = (
            len({j > threshold or (j == threshold and not strict) for j in possible})
            > 1
        )
        if split and V[s] < 1:
            s += 1
        return s, split

    def simulate(virtual_first):
        law = defaultdict(F)

        def walk(weight, orig, rect, active, done, rep, i0, classes):
            step = i0
            while step < len(sequence):
                i, t, strict = sequence[step]
                if i not in done:
                    offer, final = test(step, rect)
                    yes = orig[i] >= offer
                    group = tuple(j for j in rect[i] if (j >= offer) == yes)
                    if final or not yes:
                        total = sum(mass[j] for j in group)
                        if not yes:
                            active = active - {i}
                        for j in group:
                            # 'orig' contains the independent inputs. 'rep' contains
                            # the independently redrawn types at each resolution.
                            proxy = orig[i] if virtual_first else j
                            walk(
                                weight * mass[j] / total,
                                orig,
                                put(rect, i, (proxy,)),
                                active,
                                done | {i},
                                put(rep, i, j),
                                step,
                                classes + (yes,),
                            )
                        return
                    rect = put(rect, i, group)
                z = orig if virtual_first else rep
                if z[i] > t or (z[i] == t and not strict):
                    break
                step += 1
            z, real = (orig, rep) if virtual_first else (rep, orig)
            winner, _ = play(z)
            kept = real[winner] if winner in active else -1
            law[z, kept, classes] += weight

        for x in profiles:
            walk(
                prod(mass[i] for i in x),
                x,
                (support,) * n,
                set(range(n)),
                set(),
                x,
                0,
                (),
            )
        return law

    one = simulate(True)
    two = simulate(False)
    assert one == two
    assert sum(one.values()) == 1
    marginal = defaultdict(F)
    actual = welfare = transfers = F(0)
    for (z, kept, _), prob in one.items():
        marginal[z] += prob
        i, cost = play(z)
        transfers += cost * prob
        if i >= 0:
            welfare += V[z[i]] * prob
        if kept >= 0:
            actual += V[kept] * prob
    assert all(marginal[x] == prod(mass[j] for j in x) for x in profiles)
    charge(welfare, actual, transfers, theta)
    return len(one), int(welfare > actual), int(welfare < actual)


if __name__ == "__main__":
    print("Gate without payment, ratio", *(float(paid_option(t)) for t in (F(1, 2), F(1, 100))))
    cases = []
    for perm, strict, theta in product(
        permutations(range(n)), product((False, True), repeat=2), (F(1, 2), F(1, 100))
    ):
        seq = tuple(
            (i, t, strict[r])
            for r, t in enumerate((3, 1))
            for i in (range(n) if r == 0 else perm)
        )
        cases.append(compare(seq, theta))
    print("Auctions and priors", len(cases))
    print("Joint outcomes, welfare decreases and increases", *map(sum, zip(*cases)))
