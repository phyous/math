"""Alternate check using the cosh formula in the primary and thermal series."""

from decimal import Decimal as D, getcontext

getcontext().prec = 115


def sh(x):
    return (x.exp() - (-x).exp()) / 2


def ch(x):
    return (x.exp() + (-x).exp()) / 2


def y(a, b, x):
    u = b + (1 + a) * x
    return (1 + ch(x) * ch(u)) / (sh(x) * (ch(x) + ch(u)))


def floor(a):
    lo, hi = D("0.0001"), D("200")
    for i in range(150):
        x, z = (2 * lo + hi) / 3, (lo + 2 * hi) / 3
        if y(a, 0, x) < y(a, 0, z):
            hi = z
        else:
            lo = x
    return y(a, 0, (lo + hi) / 2)


def series(a, b, l):
    # integrated geometric expansion, term m proportional to (-1)^(m+1)*exp(-m*(b+sx))
    J = S = D(0)
    for s, sign in [(a, 1), (a + 2, -1)]:
        u = (-(b + s * l)).exp()
        v = u
        m = 1
        while abs(v) > u * u * D("1e-55"):
            J += sign * v / (s * m)
            S += v / s
            m += 1
            v *= -u
    return S / J, a * (a + 2) / 2 * b * J


def quiet(a, b):
    lo, hi = D(0), D(200)
    for i in range(130):
        mid = (lo + hi) / 2
        if series(a, b, mid)[0] > 1:
            lo = mid
        else:
            hi = mid
    return hi, series(a, b, hi)[1]


def show(*xs):
    print(*[f"{x:.12g}" for x in xs])


for r in ("10", "4", "3", "2.5", "2.2", "2.1", "2.05", "2.02", "2.01"):
    a = 2 / (D(r) - 1)
    f = floor(a)
    n = 1 / (D(r) - 2)
    if n >= 1:
        l, w = quiet(a, 1 / (n + 1))
        show(D(r), f, l, w, w / (1 - f), w * n * 2**n, (1 - f) * n * 2**n)
        if n == 10:
            show(*series(a, 1 / (n + 1), D("4.04922")))
    else:
        show(D(r), f)
