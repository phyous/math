"""Independent release-window matching test of the prefix lemma.
Python standard library only. Labels in the oracle are array positions.
"""

from itertools import product
from random import Random


def matching(records, B, T):
    # A selected packet can occupy any of B successive service slots
    # starting at release. FIFO is recovered by uncrossing inversions.
    # Weighted greedy uses the transversal matroid and augmenting paths.
    chosen = [None] * T

    def visit(i, seen):
        release = records[i][0]
        for t in range(release, min(release + B, T)):
            if t in seen:
                continue
            seen.add(t)
            if chosen[t] is None or visit(chosen[t], seen):
                chosen[t] = i
                return True
        return False

    for i in sorted(range(len(records)), key=lambda i: -records[i][1]):
        visit(i, set())
    return sum(records[i][1] for i in chosen if i is not None)


def witness(records, w, B, n, h):
    # h=None is a drain. It suffices to include |w|+1 future arrival slots
    # to test the proposed witness; no post-cut service cap for a drain.
    if h is not None and len(w) > h:
        return False, 0
    T = n + (len(w) + B + 1 if h is None else h)
    future = range(n, n + (len(w) + 1 if h is None else h))
    trials = 0
    for times in product(future, repeat=len(w)):
        trials += 1
        rows = records + [(t, v, 1) for t, v in zip(times, w)]
        marks = [r for r in rows if r[2]]
        weight = sum(r[1] for r in marks)
        if matching(marks, B, T) == weight == matching(rows, B, T):
            return True, trials
    return False, trials


def candidate(records, w, B, n, h):
    b = G = 0
    u = [0] * (B - 1)
    for t in range(n):
        arrivals = [v for i, v, _ in records if i == t]
        b += sum(int(m) for i, _, m in records if i == t)
        if b > B:
            return False
        b = max(0, b - 1)
        merged = sorted(u + [0] + arrivals, reverse=True)
        G += merged[0]
        u = merged[1:B]
    if h is None:
        h = b + len(w) + B
    if b + len(w) > h:
        return False
    c = min(B, h)
    m = min(B - 1, h)
    k = min(len(w), c - b)
    p = min(m, c - k)
    return G + sum(u[:p]) == sum(v for _, v, mk in records if mk) and (
        p == m or u[p] <= sorted(w, reverse=True)[k - 1]
    )


def main():
    rng = Random(33441)
    total = yes = trials = 0
    for B in range(1, 8):
        for h in (None, 0, 1, 2, 3, 4, 5):
            for iteration in range(150):
                n = rng.randint(1, 5)
                w = [rng.randint(1, 7) for _ in range(rng.randint(0, 4))]
                rows = []
                for t in range(n):
                    for _ in range(rng.randint(0, min(4, B + 1))):
                        v = rng.randint(1, 7)
                        mark = (
                            iteration % 3 == 0
                            or v >= 4
                            and iteration % 3 == 1
                            or iteration % 3 == 2
                            and bool(rng.getrandbits(1))
                        )
                        rows.append((t, v, mark))
                predicted = candidate(rows, w, B, n, h)
                exact, k = witness(rows, w, B, n, h)
                assert predicted == exact, (B, n, h, rows, w, exact)
                total += 1
                yes += exact
                trials += k
    print("prefixes", total, "positive", yes, "suffix placements", trials)

    # Integer values in units of e=1.
    checks = 0
    for B in range(2, 16):
        for P in (2, 7, 100, 1000000):
            for T in (3 * B - 2, 4 * B):
                opening = [(0, 1, 0)] * (B - 1) + [(i, P, 1) for i in range(B - 1)]
                f = opening + [(2 * B - 2, P, 1)] * B
                g = opening + [(B - 1, P, 1)] * B
                assert matching(f, B, T) == (2 * B - 1) * P + B - 1
                assert matching(g, B, T) == (2 * B - 1) * P
                assert matching(g[: B - 1] + g[B:], B, T) < (2 * B - 1) * P
                checks += 1
    print("normalized jump instances", checks)
    for P in range(11, 111):
        M = 2 * P - 3
        d = P - 6
        H = M + d + 10
        K = H + 10
        f = [(0, 1, 0), (0, P, 1), (2, H - d, 0), (2, H, 1), (3, K, 1), (3, K, 1)]
        g = f[:2] + [(1, P, 0), (1, M, 1)] + f[2:]
        for T in (5, 7):
            assert matching(f, 2, T) == 1 + P + H + 2 * K
            assert matching(g, 2, T) == P + M + H + 2 * K
            assert matching(g[:4], 2, T) == 2 * P + M > 2 * (1 + M)
            assert matching(g[:6], 2, T) == P + M + 2 * H - d > 2 * (1 + P + H)
            for i, (_, _, mark) in enumerate(g):
                if mark:
                    assert matching(g[:i] + g[i + 1 :], 2, T) < P + M + H + 2 * K
    print("fixed-slot instances", 200)


if __name__ == "__main__":
    main()
