"""Certified rational brackets for the layered Fourier rod, by interval shooting."""

from fractions import Fraction as Q
from itertools import permutations

D = 1000


def bracket(order):
    n = len(order)
    size = 12 * n * 10**11
    unit = size // n

    def primitive(t, j):
        # 12*size^3 times an antiderivative of k_j at T=t/size.
        c = (2 * j + 1) * unit // 2
        return 4 * (t - c) ** 3 + unit**2 * t

    def step(u, j, drop, up):
        if u < 0:
            return -1
        target = primitive(u, j) - drop
        if target < primitive(0, j):
            return -1
        if target == primitive(0, j):
            return 0
        lo, hi = 0, u
        while hi - lo > 1:
            m = (hi + lo) // 2
            if primitive(m, j) <= target:
                lo = m
            else:
                hi = m
        return hi if up and primitive(lo, j) < target else lo

    def end(m):
        # Trial flux m/D times the ordered design's reverse reference flux.
        drop, remainder = divmod(2 * unit**3 * m, D)
        assert not remainder
        lo = hi = size
        for j in order:
            lo = step(lo, j, drop, False)
            hi = step(hi, j, drop, True)
            assert lo <= hi
        return lo, hi

    # A definitely positive final temperature implies the trial flux is too small.
    lo, hi = 0, 12 * n * n * D
    assert end(lo)[0] > 0 and end(hi)[1] < 0
    while hi - lo > 1:
        m = (lo + hi) // 2
        a, b = end(m)
        if b < 0:
            hi = m
        elif a > 0:
            lo = m
        else:
            # A trial exactly on or near the root. Keep a verified two-step bracket.
            lo, hi = m - 1, m + 1
            assert end(lo)[0] > 0 and end(hi)[1] < 0
            break
    return Q(lo, D), Q(hi, D)


def check_centered(n):
    # Direct integration in reverse on the prescribed equal temperature intervals.
    h = Q(1, n)
    floor = h * h / 12
    reverse = h * h / 6
    for j in range(n):
        a, b, c = j * h, (j + 1) * h, (j + Q(1, 2)) * h
        area = (b**3 - a**3) / 3 - c * (b * b - a * a) + (b - a) * (c * c + floor)
        assert area == reverse * h
    lo, hi = bracket(tuple(range(n)))
    if n == 1:
        assert lo <= 1 <= hi
    else:
        assert lo > Q(n * n + 1, 2)
    assert hi < 12 * n * n
    print(f"{n:2} materials, reverse flux {reverse}, ratio ({float(lo):.3f}, {float(hi):.3f})")
    return lo, hi


if __name__ == "__main__":
    for n in (1, 2, 3, 4, 6, 8, 12, 16, 24, 32):
        check_centered(n)
    bounds = {o: bracket(o) for o in permutations(range(4))}
    ratios = {
        o: (lo / bounds[o[::-1]][1], hi / bounds[o[::-1]][0]) for o, (lo, hi) in bounds.items()
    }
    order = (0, 1, 2, 3)
    runner_up = max(hi for o, (lo, hi) in ratios.items() if o != order)
    assert runner_up < ratios[order][0]
    print(
        f"Of the 24 equal-layer permutations at n=4, the specified order wins. All others below {float(runner_up) + 0.001:.3f}."
    )
