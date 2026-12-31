"""Exact random tests of the all-store message encoding at strict prices."""

from fractions import Fraction as F
from itertools import combinations
from random import Random

rng = Random(718)
counters = [0] * 7


def trial(k, case):
    powers = [F(2) ** rng.randrange(-12, 13) for _ in range(k)]
    rates = [F(1), F(3, 4), F(1, 2), F(1, 3), F(1, 5), F(1, 7)][:k]
    T = 50
    eps = rng.choice([F(1, 2), F(1, 10), F(1, 50), F(1, 1000)])
    delta = eps / (2 * k)
    V = range(k)
    lam = [F(1)]
    ties = {}
    times = rng.sample(range(T), k - 1)
    if case % 3 == 1:
        times = [times[0]] * (k - 1)
    for i, t in enumerate(times, 1):
        j = 0 if case % 3 == 1 else rng.randrange(i)
        lam.append(lam[j] * (rates[i] / rates[j]) ** t)
        ties[t] = i
    witness = []
    for t in range(T):
        prices = [lam[i] / rates[i] ** t for i in V]
        ordered = sorted(V, key=prices.__getitem__)
        if t in ties:
            c = prices[ties[t]]

            def fraction(i, prices=prices, c=c):
                if prices[i] == c:
                    return F(rng.randrange(1, 100), 100)
                return int(prices[i] < c)

            x = [powers[i] * fraction(i) for i in V]
        else:
            d = rng.choice([F(0), F(0), F(0), F(1, 2), F(4)])
            x = [F(0)] * k
            for i in ordered:
                x[i] = min(powers[i], d)
                d -= x[i]
        witness.append(x)
    E = [sum(x[i] / rates[i] ** t for t, x in enumerate(witness)) for i in V]
    assert min(E) > 0
    new = [F(0)] * k
    links = []
    for t, x in enumerate(witness):
        B = [E[i] * rates[i] ** t for i in V]
        order = sorted(V, key=lambda i: -B[i])
        marked = any(min(B[i], B[j]) >= delta * max(B[i], B[j]) for i, j in combinations(V, 2))
        y = [F(0)] * k
        if not marked:
            counters[0] += 1
            remaining = sum(x)
            for i in order:
                y[i] = min(powers[i], remaining)
                remaining -= y[i]
            counters[1] += int(y != x)
        else:
            partial = [i for i in order if 0 < x[i] < powers[i]]
            for i in V:
                if x[i] == powers[i]:
                    y[i] = powers[i]
            counters[2] += int(len(partial) > 2)
            remaining = sum(x) - sum(y)
            for h, i in enumerate(partial):
                if h == len(partial) - 1:
                    y[i] = remaining
                else:
                    j = partial[h + 1]
                    links.append((i, j, t))
                    assert lam[i] / rates[i] ** t == lam[j] / rates[j] ** t
                    step = delta * B[i]
                    q = sum(x[m] for m in partial[h + 1 :]) // step
                    assert q <= k * B[j] // step
                    raw = remaining - q * step
                    counters[3] += int(raw < 0 or raw > powers[i])
                    y[i] = max(F(0), min(raw, powers[i]))
                    assert y[i] <= x[i] + step
                remaining -= y[i]
            assert remaining == 0
        assert sum(x) == sum(y) and all(0 <= y[i] <= powers[i] for i in V)
        for i in V:
            new[i] += y[i] / rates[i] ** t
    components = list(V)
    inferred = {0: F(1)}
    for i, j, t in links:
        assert components[i] != components[j]
        a, b = components[i], components[j]
        components = [a if c == b else c for c in components]
    if len(links) == k - 1:
        for _ in V:
            for i, j, t in links:
                for a, b in ((i, j), (j, i)):
                    if b in inferred:
                        inferred[a] = inferred[b] * (rates[a] / rates[b]) ** t
        assert [inferred[i] for i in V] == lam
        counters[4] += 1
    counters[5] += int(any(new[i] > E[i] for i in V))
    counters[6] += 1
    assert all(new[i] <= (1 + eps) * E[i] for i in V)


for k in range(2, 7):
    for j in range(80):
        trial(k, j)
print("unmarked slots, changed, 3+ ties, clips, full trees, overuse cases, trials", counters)
