"""Exact independent check of the query-conditioned midpoint schedule.

Python 3 standard library. Integer arithmetic takes each horizontal length
outside the norm before summing. Evaluate the central tilt with outward
integer square roots and the 19/40 tilt using monotonic bounds per coarse
block of successive horizontal levels. This second calculation also tests
the normalization by using the lower endpoint in every denominator.
"""

from fractions import Fraction as Q
from math import isqrt

P, QY, RHO, ETA, K = map(
    Q, (".39864636", ".2052259", "2.05669115", ".093026665", "1.81228397")
)
M = 200000
SCALE = 10**24
BOUND = Q(".377017273549")


def ln_unit(z):
    # On [1,2], twice atanh of (z-1)/(z+1). Round each term down separately.
    assert 1 <= z <= 2
    w = (z - 1) / (z + 1)
    n = 40
    lo = sum(int(SCALE * 2 * w**k / k) for k in range(1, 2 * n, 2))
    assert 2 * w ** (2 * n + 1) / (2 * n + 1) / (1 - w * w) < Q(1, SCALE)
    return Q(lo, SCALE), Q(lo + n + 1, SCALE)


LN2 = ln_unit(Q(2))


def log(x, upper):
    # Upper and lower bounds in bits
    y = x
    n = 0
    while y < 1:
        y *= 2
        n -= 1
    while y > 2:
        y /= 2
        n += 1
    assert isinstance(y, Q)
    return n + ln_unit(y)[upper] / LN2[not upper]


def entropy_low(p):
    return -p * log(p, True) - (1 - p) * log(1 - p, True)


def score_high(t, c):
    hp, hq = map(entropy_low, (P, QY))
    R = hp + hq - 1
    assert R > 0
    F = (
        log(c, True)
        - t * (hp + (1 - P) * log(RHO, False))
        - (1 - t) * (hq + QY * log(ETA, False))
    )
    assert F > 0
    return F / R


def upper_root(x, n):
    a = int(x * SCALE**n)
    assert a > 0
    r = 2 ** ((a.bit_length() + n - 1) // n)
    while True:
        y = ((n - 1) * r + a // (r ** (n - 1))) // n
        if y >= r:
            break
        r = y
    assert r**n <= a < (r + 1) ** n
    return Q(r + 1, SCALE)


def check():
    # S is a common denominator for outward rounding. j=1 is the first
    # rise from the origin. Its abscissa is zero and the following
    # horizontal length is 3s/(2m), with s=sqrt(eta/k).
    S = SCALE
    n = M
    a = int(RHO * S)
    b = int(ETA * S)
    c = int(K * S)
    assert a == RHO * S and b == ETA * S and c == K * S and S % (n * n) == 0
    assert c > b > 0 and a > 0 and b < a
    s = isqrt(b * S * S // c)
    # du_j lies in [lo,hi]/(2n*S), w_j=S/sqrt(k+v_j²) rounded down.
    lo = lambda j: (
        3 * s if j == 1 else 2 * s if j < n else 2 * n * S - (2 * n - 1) * (s + 1)
    )
    hi = lambda j: (
        3 * (s + 1) if j == 1 else 2 * (s + 1) if j < n else 2 * n * S - (2 * n - 1) * s
    )
    w = lambda j: isqrt(S**3 // (c + j * j * (S // (n * n))))
    # Lower bound on G in units 1/S
    G = sum(lo(j) * w(j) for j in range(1, n + 1)) // (2 * n * S)
    assert 0 < G < S and lo(n) > 0

    # Exact upper sum, upward square roots at scale 1/S
    hcost = vcost = 0
    for j in range(1, n + 1):
        base = a + j * j * (S // (n * n))
        u = w(j) + 1
        hmax = base * (S * G**2 + b * u**2) // G**2
        hcost += hi(j) * (isqrt(hmax) + 1)
        # Upper abscissa of this rise, units 1/(2n*S).
        X = (2 * j - 1) * (s + 1) if j > 1 else 0
        vcost += isqrt(b * S + X * X // (4 * n * n)) + 1
    center = Q(hcost, 2 * n * S * S) + Q(vcost, n * S)
    central_score = score_high(Q(1, 2), center)
    assert central_score < BOUND, "conditioned central upper"

    # For the flank v and the abscissa increase while w decreases.
    # Use only the two ends of each 40-level bin. Every horizontal
    # charge is du*(rho+v^(40/19))^(19/40)
    #                *(1+eta*(w/G)^(40/21))^(21/40).
    flank = Q(0)
    for j in range(1, n + 1, 40):
        last = min(j + 39, n)
        v = Q(last, n)
        W = Q(w(j) + 1, G)
        rho = RHO + upper_root(v**40, 19)
        z = 1 + ETA * upper_root(W**40, 21)
        unit = upper_root(rho**19 * z**21, 40)
        length = Q(sum(hi(i) for i in range(j, last + 1)), 2 * n * S)
        uv = Q((2 * last - 1) * (s + 1), 2 * n * S)
        vertical = upper_root((ETA + upper_root(uv**40, 21)) ** 21, 40)
        flank += length * unit + Q(last - j + 1, n) * vertical
    flank_score = score_high(Q(19, 40), flank)
    assert flank_score < BOUND, "conditioned flank upper"
    for label, x in (("central", central_score), ("flank", flank_score)):
        print(f"{label} < 0.{int(x * 10**18) + 1:018d}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O.")
    check()
