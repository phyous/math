"""Test the distinction between rarity and cancellation using a finite path law.
The Markov example is not an equation for the fluid or a model of singularity.
"""

from fractions import Fraction as Q
from itertools import product
from math import exp, log, sqrt

# Transition probabilities are these integer weights divided by 20.
# Entering state 0 multiplies the signed signal by +1. Entering state 1
# multiplies by +4 with chance 5/8 and by -4 otherwise, independently given
# the transition. Both conditional means are 1, so E Z = 1 at all horizons.
W = ((18, 2), (9, 11))
assert 4 * (5 - 3) == 8


def perron(q):
    # Largest root of t² - trace*t + det for P diag(1,4^q).
    x = 4**q
    trace = (18 + 11 * x) / 20
    det = (18 * 11 - 9 * 2) * x / 400
    t = (trace + sqrt(trace * trace - 4 * det)) / 2
    # Differentiate the characteristic equation, q is the variable.
    gp = (11 * x / 20 * t - det) * log(4) / ((2 * t - trace) * t)
    return log(t), gp


g1, slope = perron(1)
g2, _ = perron(2)
rarity = slope - g1
gap = g2 - 2 * g1
assert 0 < rarity < gap
assert abs((perron(1.00001)[0] - perron(0.99999)[0]) / 0.00002 - slope) < 1e-8
for i in range(50):
    x = i / 25
    assert perron(x + 0.02)[0] < (perron(x)[0] + perron(x + 0.04)[0]) / 2


def brute(n):
    # Sum signed and absolute contributions over raw sign paths.
    answer = [0, 0, 0]
    for moves in product((0, 1, -1), repeat=n):
        weight = 1
        s = 0
        z = 1
        for j in moves:
            weight *= W[s][abs(j)] * ({0: 8, 1: 5, -1: 3}[j])
            z *= 1 if j == 0 else 4 * j
            s = abs(j)
        for i, m in enumerate((z, abs(z), z * z)):
            answer[i] += m * weight
    return tuple(Q(t, 160**n) for t in answer)


def audit(a, n):
    # a[k] is the ordinary unnormalized mass of paths with k large factors.
    denom = 20**n
    assert sum(a) == denom
    first = sum(z << (2 * k) for k, z in enumerate(a))
    second = sum(z << (4 * k) for k, z in enumerate(a))
    if n <= 8:
        assert brute(n) == (1, Q(first, denom), Q(second, denom))
    assert 0 < first * first - denom**2 < second * denom - denom**2
    mean = Q(sum(k * (z << (2 * k)) for k, z in enumerate(a)), first)
    # Sort by absolute contribution to find exact smallest ordinary
    # mass giving half of the proposal, allowing a uniform tie breaker.
    need = Q(first, 2)
    cost = Q()
    for k in range(n, -1, -1):
        take = min(need, a[k] << (2 * k))
        cost += Q(take, 1 << (2 * k))
        need -= take
        if need == 0:
            break
    assert 0 < cost < denom and need == 0
    lg = lambda r: log(r) - log(denom)
    kurt = (log(second) + log(denom) - 2 * log(first)) / n
    kl = (log(4) * float(mean) - lg(first)) / n
    rate = (log(denom) + log(cost.denominator) - log(cost.numerator)) / n
    if n in (4, 32, 128, 512, 1024):
        print("steps", n, "KL/time", kl, "half mass rate", rate, "moment gap", kurt)
    if n == 1024:
        assert (
            abs(kl - rarity) < 0.004
            and abs(rate - rarity) < 0.01
            and abs(kurt - gap) < 0.004
        )
        assert abs(lg(first) / n - g1) < 0.004
        assert abs(lg(second) / n - g2) < 0.006


print("limiting rates", rarity, gap, "per-step factors", exp(rarity), exp(gap))
u, v = [1], [0]
for steps in range(1, 1025):
    pairs = list(zip(u, v, strict=True))
    u = [18 * x + 9 * y for x, y in pairs] + [0]
    v = [0] + [2 * x + 11 * y for x, y in pairs]
    if steps <= 8 or steps in (32, 128, 512, 1024):
        audit([x + y for x, y in zip(u, v, strict=True)], steps)
