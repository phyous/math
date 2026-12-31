# /// script
# requires-python = ">=3.12"
# dependencies = ["python-flint==0.9.0"]
# ///
"""A separate Pauli-coordinate calculation with real ball arithmetic."""

from flint import arb, ctx

ctx.prec = 192


def score(x, y, t):
    a = (x[0] ** 2 + x[1] ** 2).sqrt()
    b = (y[0] ** 2 + y[1] ** 2).sqrt()
    c = ((1 - a * a) / (1 - b * b)).log() / 2
    h = [r * a.atanh() / a - s * b.atanh() / b for r, s in zip(x, y)]
    n = (h[0] ** 2 + h[1] ** 2).sqrt()
    dot = (h[0] * x[0] + h[1] * x[1]) / n
    q = t * c + ((t * n).cosh() + dot * (t * n).sinh()).log()
    return q / t if t > 0 else q


def case(m, u, k):
    r = 1 - 2 * m
    x = (arb(0), r)
    y = (r * 2 * u * (1 - u * u).sqrt(), r * (1 - 2 * u * u))
    z = (k * y[0], y[1])
    return [score(x, y, -1), score(x, z, -1), score(y, x, arb(1) / 5), score(z, x, arb(1) / 5)]


if __name__ == "__main__":
    for j in (3, 4, 5, 6, 7, 8, 9, 10, 12, 48):
        m = arb(1) / (10**j if j != 48 else 1 + 2**48)
        v = case(m, arb(1) / 8, -arb(2) / 5)
        print(j, *(x.str(12) for x in v))
        assert (v[1] > v[0]) == (j >= 5) and (v[3] > v[2]) == (j >= 7)
    for j in (50, 100, 200, 250, 300, 400, 500, 1000):
        v = case(arb(1) / j, arb(1) / 3, -arb(24) / 25)
        print("m=1/", j, *(x.str(12) for x in v[:2]))

    v = case(arb(1) / 1000, arb(1) / 3, arb(24) / 25)
    for score_value, expected in zip(v, ("1.22442511252", "1.28808190372")):
        assert abs(score_value - arb(expected)) < arb("6e-12")
    assert v[1] > v[0]
