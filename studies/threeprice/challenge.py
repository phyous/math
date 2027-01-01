"""Independent rational verifier of the three-site geometric certificate.

Checks sufficient inequalities without running an optimizer or computing
numerical square roots. Does not check the Word RAM implementation.
"""

from fractions import Fraction as Q


def cop(x, y, z):
    # Weighted rectangular bound in its non-flat range.
    l, m, r = sorted([x, y, z])
    assert l > 0 and l * (m + r) > m * r
    return (l * m + l * r + m * r) ** 2 / (4 * l * m * r)


def supports(c, l, r):
    # Dual norm of l*x+r*y for sqrt(x^2 + c*x*y + y^2).
    return abs(c) < 2 and l * l - c * l * r + r * r <= 1 - c * c / 4


def check(
    mark=Q("1.354967698684"),
    move=Q("0.869080599110697"),
    out=Q("1.678953477768000100"),
    ceiling=Q("1.684940679224999700"),
):
    X = Q("1.247186875808")
    F = Q(".624013709744") / 2
    I = Q(".362954062001") / 2
    A = X - I - F
    B = X - F
    C = out - I
    p = Q(".100742231642305")
    step = Q(".177311666244484")
    assert 1 < mark and mark * mark < 2 and 0 < p < F
    v = Q("1.495670057800279")
    assert min(move, v) > step + Q(1, 2)
    # Determinant of the Gram matrix of the two moving arms and axis.
    cosprod = (B * B + C * C - A * A) / 2
    assert move < B and v < C and B * B * C * C - cosprod * cosprod > 0
    gram = (
        B * B * C * C
        + 2 * cosprod * move * v
        - B * B * v * v
        - C * C * move * move
        - cosprod**2
    )
    if gram < 0:
        return False
    # Test dual constraints by squaring the two residual moving lengths.
    a, b, c, d, e, f = map(
        Q,
        [
            ".996717068125965",
            ".734811408396029",
            ".996443599663720",
            ".737052615965845",
            ".721811395262080",
            ".748968405790669",
        ],
    )
    if not all(
        [supports(mark, a, b), supports(mark, c, d), supports(2 - mark * mark, e, f)]
    ):
        return False
    half = (ceiling - cop(p, I, step)) / 2
    s, t, r = half * (b + e) - F + p, half * (d + f) - F + p, half * (a + c)
    if (
        min(s - A, t, r) <= 0
        or t * t <= B * B + step * step - 2 * move * step
        or r * r <= C * C + step * step - 2 * v * step
    ):
        return False
    # A or B coincident with the center. No fee discount required.
    lo, hi, j, k, fac = map(Q, [".1614", ".1876", ".99827", ".71948", "1.416"])
    if not supports(mark, j, k) or min(fac * (j + hi) - out, fac * (k + lo) - X) <= 0:
        return False
    assert fac * cop(lo, hi, Q(1)) < ceiling
    # Center at the remaining vertex. The AB price is <=1.
    assert supports(2 - mark * mark, Q(".73"), Q(".73"))
    assert B / Q(".73") + F < ceiling
    assert out < ceiling
    return True


if __name__ == "__main__":
    assert check()
    mutants = {
        "mark": Q("1.35496769868"),
        "move": Q(".869080599111"),
        "out": Q("1.67895347779"),
        "ceiling": Q("1.6849406792"),
    }
    for key, val in mutants.items():
        assert not check(**{key: val}), key
    print(
        "Exact interior and vertex tests passed. Rejected",
        len(mutants),
        "bad certificates.",
    )
