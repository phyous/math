"""Independent higher-density and generator controls.  No imports from the draft."""

from fractions import Fraction as Q
from math import comb


def projection():
    # 5 tested labels, two untested; all residuals have exactly two 1s.
    eta = Q(131, 256) / (1 - Q(125, 256) * Q(2491, 2**18))
    t, p = Q(".15279827"), Q(".397676")
    s = (p - t) / (1 - t)
    lam = s / p - s
    Y = 31
    cases = strict = missing = 0
    for J in range(128):
        e = (J & Y).bit_count()
        u = (J & ~Y).bit_count()
        revealed = 0
        for hh in range(6 - e):
            traces = sum(
                comb(hh, r) for r in range(max(0, 2 - (5 - hh)), min(2, hh) + 1)
            )
            revealed += traces * comb(5 - e, hh) * lam**hh * (1 - lam) ** (5 - e - hh)
        bound = revealed * (s / p) ** e * eta**u
        actual = 0
        for D in range(128):
            if J & ~D:
                continue
            r = (D & Y).bit_count()
            q = (D & ~Y).bit_count()
            # best likelihood over weight-2 residuals takes both hits when possible
            z = min(2, r)
            LR = t ** (2 - z) / p**2
            actual += s**r * (1 - s) ** (5 - r) * eta**q * (1 - eta) ** (2 - q) * LR
        assert actual <= bound
        strict += actual < bound
        missing += actual > bound * p**e
        cases += 1
    print(
        "Distinct generator constraints",
        cases,
        "strict",
        strict,
        "failed with s instead of s/p",
        missing,
    )
    assert 0 < missing < strict + 1


def tail(k, u, p):
    if k > u:
        return 0
    return sum(comb(u, i) * p**i * (1 - p) ** (u - i) for i in range(k, u + 1))


def losses():
    h, r, r2 = Q(20, 256), Q(131, 256), Q(89, 125)
    alpha = (r2 - r) / (1 - r)
    t = h + (1 - h) * r2
    q = (1 - h) * r2 / t
    k = 25
    # A single parallel class with arbitrary runs of equal-priority levels.
    # Surviving candidates stop at the first H hit even if in another run.
    # L_k(D)=max(0,|D|-k), Delta=(u-|D|)*1{|D|>=k}.
    N = 192
    table = []
    rawdefect = 0
    for u in range(N + 1):
        loss = (1 - r) * u * tail(k, u - 1, r)
        old = r * u * tail(k, u - 1, r) - k * tail(k + 1, u, r)
        new = r2 * u * tail(k, u - 1, r2) - k * tail(k + 1, u, r2)
        assert alpha * loss + old <= new
        rawdefect += new > r2 * q ** (k - 1) * (u - int(u > 0))
        table.append((loss, old, new))
    assert rawdefect > 0
    ratios = []
    runs = 0
    for pattern in [
        (26,),
        (32,),
        (48,),
        (72,),
        (128,),
        (192,),
        (48, 48, 48),
        (3, 55, 2, 40),
        (1, 30, 47, 40, 59),
    ]:
        a = 0
        for n in pattern:
            law = [(1 - h) ** (a + j) * (h if j < n else 1) for j in range(n + 1)]
            excess = sum(law[j] * (j - int(a == 0 and j > 0)) for j in range(n + 1))
            loss, old, new = [
                sum(law[j] * table[j][c] for j in range(n + 1)) for c in range(3)
            ]
            assert 0 <= alpha * loss + old <= new <= r2 * q ** (k - 1) * excess
            if excess:
                ratios.append(loss * alpha / (r2 * q ** (k - 1) * excess))
            a += n
            runs += 1
    print(
        "Rank-one classes: 193 conditioned sizes;",
        rawdefect,
        "reject conditioning before decay.",
    )
    print("Level-runs checked", runs, "max spill vs certificate", float(max(ratios)))
    assert max(ratios) > Q(1, 10)


def alternative():
    # No logarithms, rounding or interval objective: direct decimal power, high precision.
    from decimal import Decimal as D
    from decimal import getcontext

    getcontext().prec = 75
    h, tau, r = D(20) / 256, D(2491) / (2**18), D(131) / 256
    d, k, L = D(".92211767"), D(25), D("1.037307")
    A, b, kl = D(".01505689"), D(".02694148"), D(".11110652")
    x, m, F = D("1.12729"), D("3.92925"), D(".05132444")
    P = 2**25
    E = D(20787) / 2
    step = D(2299) / (2**34)
    B = (1 + step) ** P
    beta = 1 - 1 / B
    c = (1 - r) * tau
    K = k + x
    b0 = K * tau / L
    margin = (r - (1 - c) * (b + kl + A) / d - m * r / k - K * c) / 4
    penalty = K * c / 4 + K * r / k * (D(".7") + F / b0)
    net = margin - penalty / (B - 1)
    ratio = b0 * (1 - h) * beta * (beta / step - E) * net / (K * P)
    print("B", B, "inverse at actual B", 1 / ratio)
    assert 17969 < 1 / ratio < 17970


if __name__ == "__main__":
    projection()
    losses()
    alternative()
