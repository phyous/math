"""Adversarial check of the transition table by a separate backward recurrence."""

from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product

from check import machine


def expanded(d, t, deleting, length):
    m = 1 << d
    S = 4 * d + 3
    # All m addresses occupied, nonconsecutive reverse target order.
    hidden = {m - 1 - 2 * j: (m - 1 - j, j) for j in range(m // 2)}
    T = machine(d, t, hidden, deleting)
    Z = machine(d, t, {}, deleting)
    states = list(T)
    assert set(T) == set(Z)
    idx = {s: i for i, s in enumerate(states)}

    def cols(table):
        return [[tuple(idx[x] for x in table[s][b]) for s in states] for b in range(2)]

    A = cols(T)
    B = cols(Z)
    zero = [1] * len(states)
    nwords = mixed = 0

    def advance(c, v):
        return [sum(map(v.__getitem__, lst)) for lst in c]

    def visit(w, a, b):
        nonlocal nwords, mixed
        nwords += 1
        u = len(w)

        # For each possible tree entry or clock launch, independently reconstruct delta.
        def delta(prefix, h):
            end = h + S - len(prefix)
            if end >= u:
                return 0
            r = prefix + w[h:end]
            if r[-d - 3 : -2] != "0" * d + "1":
                return 0
            addr = int(r[:d], 2)
            j = int(r[d : 3 * d : 2], 2)
            pos, neg = hidden.get(j, (-1, -1))
            return ((addr == neg) - (addr == pos)) * (u - end)

        dd = {s: x - y for s, x, y in zip(states, a, b) if x != y}
        if dd:
            mixed += 1
        if u <= 3 * d + 3:
            assert not dd
        else:
            affected = set()
            for s in states:
                rhs = 0
                if s[0] == "A":
                    rhs = delta(s[1], 0)
                    if rhs:
                        affected.add(len(s[1]))
                if s[0] == "C":
                    rhs = sum(
                        delta("", h)
                        for h in range((-s[1]) % S, min(S * t - s[1], u - S), S)
                    )
                assert rhs == dd.get(s, 0), (w, s, rhs, dd)
            assert len(affected) <= 1
        if u < length:
            for j in range(2):
                visit(str(j) + w, advance(A[j], a), advance(B[j], b))

    visit("", zero, zero)
    print(
        "basis rows",
        d,
        t,
        deleting,
        length,
        nwords,
        len(states),
        nwords * len(states),
        mixed,
    )


def capped_rows(n):
    # Distinct rows reachable within n bits lie in [0,2^n]^n, hence these differences cover every pair.
    vectors = [d for d in product(range(-(2**n), 2**n + 1), repeat=n) if any(d)]
    for p in range(1, 10):
        cases = Counter()
        if p < n:
            for order in permutations(range(n)):
                for masks in product((0, 1), repeat=n):
                    groups = []
                    for j in range(0, n, p):
                        g = order[j : j + p]
                        groups.extend(
                            [
                                tuple(int(i in g) for i in range(n)),
                                tuple(masks[i] if i in g else 0 for i in range(n)),
                            ]
                        )
                    cases[tuple(groups)] += 1
            target = F(1, 2)
        else:
            for c in product(range(p // n + 1), repeat=n):
                cases[(c,)] += 1
            target = F(1, 1 + p // n)
        miss = max(
            sum(
                count
                for queries, count in cases.items()
                if all(sum(a * b for a, b in zip(c, v)) == 0 for c in queries)
            )
            for v in vectors
        )
        assert F(miss, sum(cases.values())) <= target
        print("exact round", p, len(vectors), F(miss, sum(cases.values())))


def differences():
    # Maximum adjacent difference of binomial(k,1/2) times k+1.
    high = F(0)
    for k in range(2049):
        v = 1
        h = 1
        for j in range(1, k // 2 + 1):
            u = v * (k + 1 - j) // j
            h = max(h, u - v)
            v = u
        r = F(h * (k + 1), 1 << k)
        high = max(r, high)
    assert high <= 2
    print("binomial variation", high)


if __name__ == "__main__":
    expanded(2, 3, True, 14)
    expanded(3, 2, False, 16)
    capped_rows(3)
    differences()
