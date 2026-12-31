"""Check the dispatch theorem against rational vertex enumeration of the original split."""

from fractions import Fraction as F
from itertools import product


def vertices(d, pa, pb, energy, alpha, beta):
    # Enumerate vertices of B's box intersected with its weighted energy cap,
    # then minimize total A used over those vertices. No greedy ordering.
    lo = [max(0, v - pa) for v in d]
    hi = [min(pb, v) for v in d]
    if any(x > y for x, y in zip(lo, hi)):
        return None
    ia = [1 / alpha**t for t in range(len(d))]
    ib = [1 / beta**t for t in range(len(d))]
    best = None
    for mask in product((0, 1), repeat=len(d)):
        v = [hi[i] if up else lo[i] for i, up in enumerate(mask)]
        slack = energy - sum(b * x for b, x in zip(ib, v))
        if slack < 0:
            continue
        need = sum(a * (q - x) for a, q, x in zip(ia, d, v))
        if best is None or need < best:
            best = need
        for t, x in enumerate(v):
            if x != lo[t]:
                continue
            extra = slack / ib[t]
            if 0 < extra < hi[t] - x:
                best = min(best, need - extra * ia[t])
    return best


def replay(d, pa, pb, a, b, alpha, beta, m):
    forced = sum(max(0, q - pa) / beta**t for t, q in enumerate(d))
    if max(d) > pa + pb or forced > b:
        return False
    earmarked = forced
    if m:
        unit = b / m
        earmarked = min(m - 1, forced // unit) * unit if b else F(0)
        store = b + unit
    else:
        store = b
    optional = b - earmarked
    for t, q in enumerate(d):
        low = max(0, q - pa)
        use = min(optional * beta**t, min(pb, q) - low)
        optional -= use / beta**t
        y = low + use
        x = q - y
        assert 0 <= x <= pa and 0 <= y <= pb
        a = (a - x) * alpha
        store = (store - y) * beta
        assert store >= 0
        if a < 0:
            return False
    return True


def grid():
    count = feasible = 0
    for alpha, beta in [(F(1), F(1, 2)), (F(3, 4), F(2, 3)), (F(3, 4), F(3, 4))]:
        for pa, pb in [(1, 1), (2, 1)]:
            for d in product(range(4), repeat=4):
                for b in [F(0), F(3, 2), F(3)]:
                    threshold = vertices(d, pa, pb, b, alpha, beta)
                    levels = {F(0), F(2), F(12)}
                    if threshold is not None:
                        levels.update([threshold, max(0, threshold - F(1, 111))])
                    for a in levels:
                        ok = threshold is not None and a >= threshold
                        assert replay(d, pa, pb, a, b, alpha, beta, 0) == ok
                        count += 1
                        feasible += ok
                        if ok:
                            for m in [1, 2, 5, 16]:
                                assert replay(d, pa, pb, a, b, alpha, beta, m)
    print("LP vertex comparisons", count, "feasible", feasible, "rounded tests", 4 * feasible)


def branches():
    total = 0
    for alpha, beta in [(F(1), F(1, 2)), (F(9, 10), F(3, 4))]:
        for k in [1, 3, 6]:
            for i in range(11):
                h = F(i, 10)
                future = [F(0)] * (k - 1) + [1 + beta**k * h, alpha ** (k + 1) * (1 - h)]
                # Force the first A discharge to y. Enumerate vertices for the remaining times.
                for j in range(11):
                    y = F(j, 10)
                    need = vertices(future, 1, 1, beta * y, alpha, beta)
                    ok = need is not None and need <= alpha * (1 + alpha ** (-k) - y)
                    assert ok == (h == y)
                    total += 1
    print("First-decision comparisons", total)
    k, m = 100, 16
    r = F(97, 100) ** k
    print(
        f"With retention 0.97 and {m} possible messages, extra fast energy at least {(1 - r) / m:.8%} for k={k}, sufficient {1 / m:.8%}."
    )
    # M+1 branches spaced 1/M apart force distinct advice under any strictly smaller backup.
    # Check the two residual energy constraints for all branch pairs.
    extra = (1 - r) / m - F(1, 10000)
    for hi in range(1, m + 1):
        for lo in range(hi):
            assert F(hi, m) - extra > F(lo, m) + r * extra / (1 - r)


if __name__ == "__main__":
    grid()
    branches()
