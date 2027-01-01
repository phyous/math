"""Independent upper check, exact rational integration and coarse monotone enclosure.

No interval-arithmetic dependency. The endpoint midpoint staircase has vertical
rises of height 1/m and fixed abscissae along each rise. In increasing order
they are 0 for the first and f(midpoint) for subsequent rises, where
f(t) = t sqrt(eta (1 + eta)/(rho - eta t²)).
"""

from fractions import Fraction as Q
from math import comb, isqrt

P, QY, RHO, ETA = map(Q, (".39808624", ".204320315", "2.065638922", ".092050413"))
M = 100000
BOUND = Q(".377309784085")
SCALE = 10**23


def upper_sqrt(x):
    return Q(isqrt(int(x * SCALE**2)) + 1, SCALE)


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


def score_high(t, c, p=P, q=QY, r=RHO, e=ETA):
    hp, hq = map(entropy_low, (p, q))
    R = hp + hq - 1
    assert R > 0
    F = (
        log(c, True)
        - t * (hp + (1 - p) * log(r, False))
        - (1 - t) * (hq + q * log(e, False))
    )
    assert F > 0
    return F / R


def center():
    # Exact two-variable binomial product. Numerator truncates with all
    # omitted coefficients negative. Denominator takes an even number as
    # the last index in the alternating expansion for (1+t²/rho)^(-1/2).
    assert 1 < RHO and 0 < ETA < 1 and ETA * (2 + ETA) < RHO
    num = [-Q(comb(2 * j, j), 4**j * (2 * j - 1)) * (ETA / RHO) ** j for j in range(16)]
    den = [Q(comb(2 * k, k), (-4) ** k) / RHO**k for k in range(65)]
    assert sum(num) > 0 and sum(den) > 0
    integral = sum(
        a * b / (2 * j + 2 * k + 1)
        for j, a in enumerate(num)
        for k, b in enumerate(den)
    )
    assert integral > 0
    C0 = upper_sqrt((1 + ETA) * (1 + RHO)) + upper_sqrt(ETA) * integral
    # C-C0 bounded by Taylor around the unconstrained stationary abscissa.
    # B''<=1/sqrt(eta),  max f'(t)^2=eta(1+eta)rho^2/(rho-eta)^3.
    # Integrate (t-midpoint)^2 on M-1 intervals and t² on the initial one.
    L2 = ETA * (1 + ETA) * RHO**2 / (RHO - ETA) ** 3
    loss = upper_sqrt(1 / ETA) * L2 * Q(M + 3, 24 * M**3)
    return score_high(Q(1, 2), C0), score_high(Q(1, 2), C0 + loss)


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


def A(v):
    # v positive
    return upper_root((1 + ETA) ** 11 * (RHO + upper_root(v**20, 9)) ** 9, 20)


def B(u):
    return upper_root((ETA + upper_root(u**20, 11)) ** 11, 20)


def abscissa(v):
    return upper_sqrt(v * v * ETA * (1 + ETA) / (RHO - ETA * v * v))


def flank():
    # For u(v) the actual step function, the cost is
    # A(1) + integral B(u(v)) dv - integral u(v) dA(v).
    # Bound u from below and above independently on each coarse interval.
    # Group the resulting A sum by endpoints so every coefficient is positive.
    g = 4096
    prev = Q(0)
    c = Q(0)
    for i in range(g):
        v = Q(i, g)
        mid = Q(1, 2 * M)
        lo = abscissa(v - mid) - Q(1, SCALE) if v >= 2 * mid else Q(0)
        hi = abscissa(min(v + Q(1, g) + mid, Q(1)))
        assert 0 <= prev <= lo <= hi < 1
        c += B(hi) / g
        if lo > prev:
            c += (lo - prev) * A(v)
        prev = lo
    c += (1 - prev) * A(Q(1))
    return score_high(Q(9, 20), c)


def outer(t):
    p, q, r, e = Q(2, 5), Q(1, 5), Q(2), Q(1, 11)
    a, n = t.numerator, t.denominator
    b = n - a
    upper = Q(0)
    v = u = Q(1)
    for i in range(1, 21):
        w = Q(20 - i, 20)
        z = w / 5
        horizontal = upper_root((1 + e) ** b * (r + upper_root(v**n, a)) ** a, n)
        power = upper_root(z**n, b) if z else Q(0)
        vertical = upper_root((e + power) ** b, n)
        upper += (u - z) * horizontal + (v - w) * vertical
        u, v = z, w
    assert u == v == 0
    return score_high(t, upper, p, q, r, e)


def main():
    if not __debug__:
        raise RuntimeError("Run without -O.")
    join = outer(Q(19, 40))
    assert join < Q(".375933549715411"), "new outer join"
    print("new outer join < 0.375933549715411")
    limit, central = center()
    edge = flank()
    out1, out2 = outer(Q(3, 8)), outer(Q(9, 20))
    assert max(out1, out2) < BOUND, "outer checks"
    assert limit < central < BOUND, "midpoint path center"
    assert edge < BOUND, "midpoint path at nine twentieths"
    for name, val in zip(
        ["continuous", "finite 1/2", "finite 9/20", "outer 3/8", "outer 9/20"],
        [limit, central, edge, out1, out2],
    ):
        # Print a strict upper bound, rounding up after 16 decimal places.
        a = int(val * 10**16) + 1
        print(f"{name} < 0.{a:016d}")


if __name__ == "__main__":
    main()
