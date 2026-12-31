"""Test the finite-message decoder with rational arithmetic, no packages.

The reference trajectories are arbitrary adjacent-swap witnesses, including
ones with coincident and intra-slot swaps. The decoder takes the message
and demands only. The audit sees reference times after decoding.
"""

from fractions import Fraction as F
from itertools import product
from math import ceil
from random import Random


def orders(k):
    def extend(p, word):
        if list(p) == sorted(p):
            yield word
        for j, (a, b) in enumerate(zip(p, p[1:])):
            if a > b:
                yield from extend(p[:j] + (b, a) + p[j + 2 :], word + (j,))

    return extend(tuple(reversed(range(k))), ())


def states(k, word):
    previous = list(reversed(range(k)))
    perms = [tuple(previous)]
    drops = []
    n = [0] * k
    for pos in word:
        i, j = previous[pos : pos + 2]
        assert i > j
        n[i] += 1
        drops.append((i, n[i]))
        previous[pos : pos + 2] = j, i
        perms.append(tuple(previous))
    assert previous == list(range(k)) and n == list(range(k))
    return perms, drops


def greedy(perm, power, retention, t, d):
    flows = [F(0)] * len(perm)
    for i in perm:
        f = min(d, power[i])
        d -= f
        flows[i] = f / retention[i] ** t
    assert d == 0
    return flows


def reference(power, alpha, d, word, times):
    k = len(power)
    perms, _ = states(k, word)
    n = [F(0)] * k
    at = []
    seq = []
    now = F(0)
    for j, end in enumerate([*times, F(len(d))]):
        while now < end:
            t = int(now)
            t1 = min(end, t + 1)
            rate = greedy(perms[j], power, alpha, t, d[t])
            seq.append((now, t1, j, n, rate))
            n = [y + (t1 - now) * r for y, r in zip(n, rate)]
            now = t1
        at.append(n)
    return at, seq


def decoder(power, alpha, E, d, word, thresholds):
    # Online routine. Read d[t] only after all prior slots are complete.
    k = len(power)
    perms, events = states(k, word)
    y = [F(0)] * k
    p = 0
    log = []
    for t, demand in enumerate(d):
        now = F(t)
        while now < t + 1:
            assert all(y[i] <= thresholds[j] for j, (i, _) in enumerate(events) if j >= p)
            expired = [j for j in range(p, len(events)) if y[events[j][0]] == thresholds[j]]
            if expired:
                p = max(expired) + 1
            rates = greedy(perms[p], power, alpha, t, demand)
            end = F(t + 1)
            for j in range(p, len(events)):
                i = events[j][0]
                if rates[i] > 0:
                    end = min(end, now + (thresholds[j] - y[i]) / rates[i])
            assert end > now
            log.append((now, end, p, y, rates))
            y = [z + (end - now) * r for z, r in zip(y, rates)]
            now = end
    return log, y


def audit(word, ref, obs, k, h):
    _, drops = states(k, word)
    u = v = skip = 0
    prior = 0
    while u < len(ref):
        t, b, q, x, r = ref[u]
        w, e, p, y, s = obs[v]
        assert p <= q
        skip += max(0, p - prior - 1)
        prior = p
        end = min(b, e)
        assert max(t, w) < end
        for z in (max(t, w), end):
            for i in range(k):
                diff = y[i] + (z - w) * s[i] - x[i] - (z - t) * r[i]
                losses = sum(a == i for a, _ in drops[:q])
                assert diff <= losses * h[i]
        if b <= e:
            u += 1
        if e <= b:
            v += 1
    assert v == len(obs)
    return skip


def challenge():
    rng = Random(9314)
    trials = overspent = skipped = simultaneous = 0
    for k in range(2, 6):
        for word in orders(k):
            perms, drops = states(k, word)
            L = len(word)
            for rep in range(2):
                n = rng.randrange(2, 11)
                eps = F(1, rng.choice([2, 3, 5, 11, 23, 100]))
                power = [F(rng.randint(1, 9), rng.randint(1, 4)) for _ in range(k)]
                alpha = sorted((F(rng.randint(7, 10), 10) for _ in range(k)), reverse=True)
                d = [sum(power) * F(rng.randrange(21), 20) for _ in range(n)]
                scale = rng.choice([1, 2, 11])
                times = sorted(F(rng.randint(0, n * scale), scale) for _ in range(L))
                simultaneous += len(set(times)) < L
                at, ref = reference(power, alpha, d, word, times)
                E = [x or F(1, 100) for x in at[-1]]
                h = [E[i] / max(1, ceil(i / eps)) for i in range(k)]
                code = [at[j][i] // h[i] for j, (i, l) in enumerate(drops)]
                thresholds = [(v + l) * h[i] for v, (i, l) in zip(code, drops)]
                # No ranks or swap times from the witness reach the decoder,
                # apart from the order word and the quantized counters.
                obs, spent = decoder(power, alpha, E, d, word, thresholds)
                skipped += audit(word, ref, obs, k, h)
                assert spent[0] <= E[0]
                assert all(y <= (1 + eps) * e for e, y in zip(E, spent))
                overspent += any(y > e for e, y in zip(E, spent))
                trials += 1
    print(
        "decoder trials",
        trials,
        "simultaneous",
        simultaneous,
        "skipped swaps",
        skipped,
        "positive extra",
        overspent,
    )
    assert trials == 1574 and min(skipped, overspent, simultaneous) > 0


def forcing():
    # Price vector for retention alpha_i=(5/6)^i. Each profile uses
    # exactly the same budgets, with a distinct required first block.
    for k in range(2, 7):
        a = [F(5, 6) ** i for i in range(k)]
        pi = [a[i] ** i for i in range(k)]
        ts = list(range(1, k)) + [2 * k + 4 + i for i in range(k)]

        def plan(ties):
            d = []
            energy = [F(0)] * k
            penalty = F(0)
            for t in ts:
                c = [p / r**t for p, r in zip(pi, a)]
                if t < k:
                    assert [j for j, w in enumerate(c) if w == 1] == [0, t]
                    boundary = F(1)
                    action = [F(w < 1) for w in c]
                    action[t] = F(1, 2) + ties[t - 1]
                    action[0] = F(1) - action[t]
                else:
                    assert len(set(c)) == k
                    i = t - 2 * k - 4
                    boundary = c[i]
                    action = [F(w < boundary) for w in c]
                    shift = ties[i - 1] / a[i] ** i if i else -sum(ties)
                    action[i] = F(1, 2) - shift * a[i] ** t
                    assert F(1, 4) <= action[i] <= F(3, 4)
                assert all(0 <= x <= 1 for x in action)
                d.append(sum(action))
                for i, x in enumerate(action):
                    energy[i] += x / a[i] ** t
                    if c[i] != boundary:
                        penalty = max(penalty, max(c[i], boundary) / abs(c[i] - boundary))
            return energy, d, penalty

        base, prefix, K = plan([F(0)] * (k - 1))
        outputs = set()
        vals = [-F(1, 4 * k), F(0), F(1, 4 * k)]
        for ties in product(vals, repeat=k - 1):
            E, d, K1 = plan(ties)
            assert base == E and d[: k - 1] == prefix[: k - 1] and K1 == K
            outputs.add(tuple(d))
        assert len(outputs) == 3 ** (k - 1)
        C = (1 + K) * sum(p * e for p, e in zip(pi, base))
        print("k", k, "profiles", len(outputs), "common-prefix constant", float(C))


if __name__ == "__main__":
    challenge()
    forcing()
