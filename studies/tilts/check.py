# /// script
# requires-python = ">=3.12"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Direct ball-arithmetic check of two finite staircases in Ye, (18.13)."""

from flint import arb as A
from flint import ctx

ctx.prec = 128
G = A(377309784085) / 10**12
MID = A(9) / 20
LOG = A(2).log()


def h(x):
    return -(x * x.log() + (1 - x) * (1 - x).log()) / LOG


def score(c, t, p, q, r, e):
    rate = h(p) + h(q) - 1
    assert rate > 0, "extraction"
    a = (1 - p) * r.log() / LOG + h(p)
    b = q * e.log() / LOG + h(q)
    return (c.log() / LOG - t * a - (1 - t) * b) / rate


def check(central, baseline=False):
    if central:
        n = 100000
        p = A(39808624) / 10**8
        q = A(204320315) / 10**9
        r = A(2065638922) / 10**9
        e = A(92050413) / 10**9
        tilts = [MID, A(1) / 2]
        caps = [377153358858657, 377309784084708]
    else:
        n = 20
        p, q, r, e = A(2) / 5, A(1) / 5, A(2), A(1) / 11
        tilts = [A(3) / 8, A(1) / 2 if baseline else MID]
        caps = [376017286253556, 374813263310983]

    assert 0 < p < 1 and 0 < q < 1 and r > 0 and e > 0
    u = v = A(1)
    totals = [A(0), A(0)]
    for i in range(1, n + 1):
        w = A(n - i) / n
        if i == n:
            z = A(0)
        elif central:
            mid = A(2 * (n - i) + 1) / (2 * n)
            z = mid * (e * (1 + e) / (r - e * mid * mid)).sqrt()
        else:
            z = w / 5
        assert u > z >= 0 and v > w >= 0, "nesting"
        for j, t in enumerate(tilts):
            left = (u - z) * (1 + e) ** (1 - t) * (r + v ** (1 / t)) ** t
            right = (v - w) * (e + z ** (1 / (1 - t))) ** (1 - t)
            totals[j] += left + right
        u, v = z, w
    assert u == v == 0
    table = []
    for c, t, cap in zip(totals, tilts, caps):
        a = score(c, t, p, q, r, e)
        print(n, t, "C", c, "F/R", a, flush=True)
        if baseline and t == A(1) / 2:
            assert A(377857665035446) / 10**15 < a < A(377857665035447) / 10**15, (
                "published central score"
            )
            continue
        assert a < G, "tilt endpoint"
        table.append((a, cap))
    return table


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O.")
    assert A(3) / 8 < MID < A(1) / 2 and A(3) / 8 < G
    table = check(False) + check(True)
    for a, cap in table:
        assert a < A(cap) / 10**15 < G, "reported table"
    check(False, baseline=True)
    print("Both fixed circuits pass. Wire exponent at most", 1 + G)
