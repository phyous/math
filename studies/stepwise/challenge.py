"""Independent test of active-to-passive agreement. Complete search over assignments."""

from itertools import product
from math import ceil


def pair(n, k):
    return k, n - k


def up(x):
    return max(0, x)


def rows(n):
    return [pair(n, i) for i in range(n + 1)]


def add(z, w, a=1):
    return tuple(u + a * v for u, v in zip(z, w))


def activation(h, x, y, p, old, ref, own, allow):
    l = add(old, x, p)
    r = add(ref, y, p)
    n = sum(x)
    for b in range(max(0, n - allow), n + 1):
        for u in rows(b):
            w = add(h, u, p)
            if any(a > max(c, d) for a, c, d in zip(w, l, r)):
                continue
            yield (
                (
                    sum(up(a - f) for a, f in zip(u, y)),
                    sum(up(a - f) for a, f in zip(w, r)),
                    -b,
                    u,
                ),
                w,
            )


def case(P, x, y, c, d, allow=5):
    best = best2 = None
    for cost, H in activation(P, x, y, 3, P, (0, 0), None, 0):
        left = add(P, x, 3)
        right = add((0, 0), y, 3)
        if best is None or best[0] > cost:
            best = (cost, H)
        for co, hw in activation(H, c, d, 2, left, right, None, allow):
            if best2 is None or best2[0] > (cost, co):
                best2 = ((cost, co), hw)
    assert best2 and best
    assert best2[0][0] == best[0]
    # Literal prefix scan starting with p=2 before p=1.
    test = 0
    for s in range(2):
        h = best[1][s]
        remaining = h - 3 * y[s]
        keep = list([2] * d[s] + [1] * 4)
        while keep and remaining > 0:
            remaining -= keep.pop(0)
        k = best2[0][1][-1][s]
        assert keep.count(2) == k
        remaining = best2[1][s] - 3 * y[s] - 2 * d[s]
        assert keep.count(1) == 4 - min(4, max(0, remaining))
        test += k != d[s]
    return int(test > 0)


if __name__ == "__main__":
    tests = changed = 0
    for P, n, m in product(product((0, 3, 4, 9), repeat=2), range(4), range(6)):
        for x, y, c, d in product(rows(n), rows(n), rows(m), rows(m)):
            changed += case(P, x, y, c, d)
            tests += 1
    print("Active-to-passive agreement tests", tests, "requiring deletion", changed)

# Dynamic programming search of one-machine joins, relaxing overlap constraints.
# L=7, No assumption of common counts between the left and right, and total
# assigned before overlap can be arbitrarily far from the true current load.
if __name__ == "__main__":
    L = 7
    # yprev inherited right prefix, t tentative running load through its preceding interval,
    # r kept, a pending at preceding removal, over cumulative excess
    states = {(0, 0, 0, 0, 0)}
    visits = overshoots = carries = 0
    for depth in range(5):
        nxt = set()
        for yprev, t, r, a, over in states:
            for p in range(yprev, L + 1):
                for y in range(L + 1):
                    # w ranges from p to L, consistent with assigning x=w-p
                    # from the left. Left true P includes y_before.
                    for w in range(p, L + 1):
                        J = w - yprev
                        for unit in (1, 2):
                            # permit large jobs first and any mixture
                            k = J // unit
                            bulk = min(k, ceil(a / unit))
                            cut = unit * bulk + min(
                                J - unit * k, max(0, a - unit * bulk)
                            )
                            nexta = max(0, a - J)
                            assert nexta == max(0, a - cut)
                            rr = r + J - cut
                            assert rr <= L and t + J <= L + over
                            assert t + J - rr <= 3 * over
                            excess = max(0, w - y)
                            nxt.add((y, t + J, rr, nexta + excess, over + excess))
                            overshoots += int(cut > a)
                            carries += int(nexta > 0)
                            visits += 1
        states = nxt
    print("Consecutive joins", visits, "overshoots", overshoots, "unpaid", carries)
