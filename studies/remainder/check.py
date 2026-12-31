"""An integer certificate for the wrong sign in a log-polygamma remainder."""

from math import comb


def ceil_ratio(num, den):
    assert den > 0
    return -((-num) // den)


def check(k=100, x=100, order=34, last=5000, places=200):
    """All intervals store endpoints multiplied by scale. Never use floats."""
    scale = 10**places
    r = []
    for n in range(order + 1):
        deg = k + n + 1
        xpow = x**deg
        partial = sum(scale * xpow // (x + j) ** deg for j in range(1, last + 1))
        tail = ceil_ratio(scale * xpow, (deg - 1) * (x + last) ** (deg - 1))
        c = comb(k + n, n)
        d = scale * x * comb(k + n - 1, n)
        lo = c * (scale // 2 + partial) - ceil_ratio(d, k)
        hi = c * (scale // 2 + partial + last + tail) - d // k
        r.append((lo, hi))
    assert r[0][0] > 0
    beta = [(0, 0)]
    for n in range(1, order + 1):
        lo, hi = n * r[n][0] * scale, n * r[n][1] * scale
        for j in range(1, n):
            products = [a * b for a in beta[j] for b in r[n - j]]
            lo -= max(products)
            hi -= min(products)
        beta.append((min(lo // d for d in r[0]), max(ceil_ratio(hi, d) for d in r[0])))
    return [(a - (k + 2) * scale, b - (k + 2) * scale) for a, b in beta[1:]], scale


if __name__ == "__main__":
    for last, digits in ((5000, 200), (8000, 230)):
        data, unit = check(last=last, places=digits)
        for n in (32, 33, 34):
            lo, hi = data[n - 1]
            lower = lo * 10**9 // unit
            upper = ceil_ratio(hi * 10**9, unit)
            print(n, "scaled log coefficient times 10^9 in", [lower, upper])
        lo, hi = data[33]
        assert 24 * unit < 1000 * lo <= 1000 * hi < 25 * unit
        assert all(bound < 0 for _, bound in data[:32])
        assert data[32][0] > 0
