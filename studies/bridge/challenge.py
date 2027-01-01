"""An independent isotropic check using the maximum of an ordinary iid walk.
No simulated flights or importance weights enter this calculation.
"""

from math import comb, fsum, log, pi, sqrt, tan

COUNTS = (2, 4, 10, 40, 200, 1000, 5000)


def simpson(n):
    assert n % 2 == 0
    # phi(t)=atan(t)/t, t=tan(theta). The two endpoint values are 1 and 0.
    th = [j * pi / (2 * n) for j in range(1, n)]
    base = [x / tan(x) for x in th]
    cur = [4.0 if j % 2 else 2.0 for j in range(1, n)]
    moments = []
    h = [1.0]
    for k in range(1, max(COUNTS)):
        cur = [x * y for x, y in zip(cur, base, strict=True)]
        moments.append(0.5 + (1 + fsum(cur)) / (6 * n))
        h.append(fsum(a * b for a, b in zip(moments, reversed(h), strict=True)) / k)
        assert 0 < h[-1] < h[-2]
    numerator, denominator = 2 * comb(800, 400), 4**400
    assert 1000 * numerator > 56 * denominator
    assert 0.081 < h[399] < 0.083
    print(
        "400 flights, coupling lower bound, numerical survival",
        numerator / denominator,
        h[399],
    )
    # Survival after n complete flights is h[n-1].
    return {k: (h[k - 2] - h[k - 1]) * k**1.5 for k in COUNTS}


def boundary(n):
    # Integrate log(1-theta/tan(theta)), removing 2 log(theta)
    # analytically. Value at the left after removal is -log(3).
    def integrand(t):
        if t == 0:
            return -log(3.0)
        if t < 0.001:
            return log(1 / 3 + t * t / 45 + 2 * t**4 / 945 + t**6 / 4725)
        return log((1 - t / tan(t)) / (t * t))

    b = pi / 2
    v = fsum(
        (1 if j in (0, n) else 4 if j % 2 else 2) * integrand(j * b / n)
        for j in range(n + 1)
    )
    from math import exp

    return exp(-(b * v / (3 * n) + 2 * b * (log(b) - 1)) / pi)


def audit():
    h1, h2 = boundary(1024), boundary(2048)
    assert abs(h1 - h2) < 1e-9 and 2.9078 < h2 < 2.9079
    anchor = h2 / (2 * sqrt(pi))
    s, t = simpson(512), simpson(1024)
    assert abs(t[2] - (1 - log(2.0)) * sqrt(2)) < 1e-10
    assert max(abs(t[k] - s[k]) for k in COUNTS) < 1e-8
    for k in COUNTS:
        print("Scaled first return", k, t[k], s[k] - t[k])
    print("Chandrasekhar H(1), limit coefficient", h2, anchor)
    assert abs(t[5000] - anchor) < 0.001
    return t


if __name__ == "__main__":
    audit()
