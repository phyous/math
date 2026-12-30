"""Verify sampling bounds and structural aliases in homogeneous jump models, Python 3.12 standard library."""

from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import exp, factorial, fsum, gcd, lcm, log, pi, sin, sqrt


@cache
def cyclotomic(n):
    """Build the primitive-root polynomial by exact monic long division."""
    a = [-1] + [0] * (n - 1) + [1]
    for d in range(1, n):
        if n % d:
            continue
        p = cyclotomic(d)
        b = [0] * (len(a) - len(p) + 1)
        for i in range(len(b) - 1, -1, -1):
            v = a[i + len(p) - 1]
            b[i] = v
            for j, c in enumerate(p):
                a[i + j] -= v * c
        assert not any(a)
        a = b
    return tuple(a)


@cache
def powers(n):
    """Coordinate vector of each root of unity in the rational power basis."""
    p = cyclotomic(n)
    f = [1] + [0] * (len(p) - 2)
    rows = []
    for _ in range(n):
        rows.append(f)
        f = [x - f[-1] * c for x, c in zip([0] + f[:-1], p[:-1])]
    assert f == rows[0]
    return rows


def rank(rows):
    """Integer elimination with content reduction (no tolerance)."""
    basis = {}
    for t in rows:
        v = list(t)
        while any(v):
            i = next(i for i, x in enumerate(v) if x)
            if i not in basis:
                basis[i] = v
                break
            w = basis[i]
            v = [w[i] * a - v[i] * b for a, b in zip(v, w)]
            g = gcd(*v)
            if g > 1:
                v = [z // g for z in v]
    return len(basis)


def inventory(group, exhaust):
    # Representatives of non-self-inverse pairs on both group and dual
    def mul(k, x):
        return tuple((k * t) % n for t, n in zip(x, group))

    pairs = [x for x in product(*map(range, group)) if x < mul(-1, x)]
    e = lcm(*group)
    p = powers(e)
    tables = []
    for x in pairs:
        cols = []
        for y in pairs:
            t = sum(i * j * (e // n) for i, j, n in zip(x, y, group)) % e
            cols.append([a - b for a, b in zip(p[t], p[-t])])
        tables.append([row for row in zip(*cols) if any(row)])
    # Structure prediction is obtained independently by forming cyclic subgroups.
    cycles = {}
    for i, x in enumerate(pairs):
        h = frozenset(mul(j, x) for j in range(e))
        cycles[h] = cycles.get(h, 0) | (1 << i)
    count = 0
    for m in range(2 ** len(pairs)) if exhaust else [(1 << i) - 1 for i in range(1 + len(pairs))]:
        prediction = sum(h.bit_count() for h in cycles.values() if h & m == h)
        forbidden = [r for i, t in enumerate(tables) if not (m >> i) & 1 for r in t]
        calculated = len(pairs) - rank(forbidden)
        assert calculated == prediction, (group, m, prediction, calculated)
        if len(group) == 1:
            n = group[0]
            if m == 1:
                assert (calculated > 0) == (n in (3, 4, 6))
            if m and (m & (m + 1)) == 0:
                bound = min(last(d) * n // d for d in range(3, n + 1) if n % d == 0)
                assert (calculated > 0) == (m.bit_count() >= bound)
        count += 1
    return count


def last(d):
    return d // 2 - (0 if d % 2 else 1 if d % 4 == 0 else 2)


def tick(n, p, m, dt):
    """First row via independent Poisson numbers of forward and backward jumps."""

    def folded(rate):
        mu = rate * dt
        a = exp(-mu)
        out = [0.0] * n
        for i in range(180):
            out[i % n] += a
            a *= mu / (i + 1)
        assert abs(fsum(out) - 1) < 3e-15
        return out

    f, b = map(folded, (p, m))
    return [fsum(f[(k + i) % n] * b[i] for i in range(n)) for k in range(n)]


def hidden():
    dt = 2 * pi / sqrt(3)
    for t in (1.0, 0.001, 1e-9):
        x = tick(6, 1 + t, 1 + t, dt)
        y = tick(6, 2 + t, t, dt)
        alt = tick(6, 2 + t, t, dt / 2)
        d = max(abs(a - b) for a, b in zip(x, y))
        assert d < 2e-15
        # At half the lag the two directions still look symmetric, but the
        # sampled matrices of these two generators are now different.
        half = max(abs(a - b) for a, b in zip(tick(6, 1 + t, 1 + t, dt / 2), alt))
        assert half > 0.01
        print(
            f"six sites, t={t:g}, difference {d:.2g}, half lag {half:.5g}, entropy {2 * log((2 + t) / t):.6g}"
        )
    for n in (5, 7, 8):
        a = tick(n, 1.001, 1.001, dt)
        b = tick(n, 2.001, 0.001, dt)
        assert max(abs(c - d) for c, d in zip(a, b)) > 1e-5


def phase(k, j, n):
    return sin(2 * pi * j * k / n)


def near():
    # Set the first independent phase(s) to integers. This is a restricted
    # constructive search, not a numerical proof of the sharp exponents.
    for n in (5, 7):
        ratios = [phase(i, 1, n) / phase(1, 1, n) for i in range(2, n // 2 + 1)]
        r = 1.0
        for a in range(1, 65537):
            d = max(abs(a * x - round(a * x)) for x in ratios)
            r = min(d, r)
            if a in (256, 4096, 65536):
                print(f"{n} sites, range 1, first turn ≤ {a}, residual {r:.8g}")
                assert 0.01 < r * a ** (2 / (n - 3)) < 5
    # Two allowed jump lengths on seven sites. The first two equations in
    # the sine transform give the third phase as A times first + B times second.
    x, y, z = [phase(k, 1, 7) for k in (1, 2, 3)]
    v, w, t = [phase(k, 2, 7) for k in (1, 2, 3)]
    A = (z * w - t * y) / (x * w - y * v)
    B = (x * t - z * v) / (x * w - y * v)
    r = 1.0
    for h in range(1, 1025):
        for j in range(-h, h + 1):
            p = h * A + j * B
            q = j * A + h * B
            r = min(r, abs(p - round(p)), abs(q - round(q)))
        if h in (16, 128, 1024):
            print(f"7 sites, range 2, first two turns ≤ {h}, residual {r:.8g}")
            assert 0.001 < r * h * h < 3


def exp_bounds(x, n=90):
    series = sum(x**i / factorial(i) for i in range(n + 1))
    assert x >= 0 and x < n + 2
    return series, series + (x ** (n + 1) / factorial(n + 1)) / (1 - x / (n + 2))


def arctan(x, limit=12):
    assert 0 < x < 1 and limit % 2 == 0
    value = sum((-1) ** i * x ** (2 * i + 1) / (2 * i + 1) for i in range(limit))
    return value, value + x ** (2 * limit + 1) / (2 * limit + 1)


def bounds():
    # Certify the finite example via rational enclosures.
    l, h = arctan(Q(1, 5))
    x, y = arctan(Q(1, 239))
    pl, pu = 16 * l - 4 * y, 16 * h - 4 * x
    sl, su = Q(141421, 100000), Q(141422, 100000)
    assert sl**2 < 2 < su**2
    assert 4 * pl * (sl - 1) > Q(52, 10)
    assert 8 * pl * sl > Q(3554, 100)
    assert 4 * pu * (su - 1) + 1 - sl / 2 < Q(11, 2)
    assert exp_bounds(Q(52, 10))[0] > 175
    assert exp_bounds(Q(3554, 100))[0] > 2500000000000000
    assert exp_bounds(Q(11, 2))[1] < 250
    assert sl / 16 - (su / 16) ** 3 / 6 > Q(1, 12)
    assert exp_bounds(Q(5, 2))[0] > 12
    observations = 60 * 10**12
    chi = Q(8, 2500000000000000) / Q(96, 100)
    assert observations * chi / 2 < Q(1, 9)
    assert Q(180000000, 8 * 3000**2) == Q(5, 2)
    print("8-site example, certified one-lag lower bound", observations)
    print("8-site example, certified two-lag upper bound", 2 * 180000000)
    dt = 4 * pi * sqrt(2)
    p = tick(8, 0.5, 0.5, dt)
    q = tick(8, 0.75, 0.25, dt)
    actual = fsum((u - v) ** 2 / u for u, v in zip(p, q))
    tv = fsum(abs(u - v) for u, v in zip(p, q)) / 2
    print(f"Poisson check: TV {tv:.9g}, chi-square {actual:.9g}, bound {float(chi):.9g}")
    assert 2e-15 < actual < float(chi)
    alt = tick(8, 0.75, 0.25, dt + 1)
    asym = fsum(a * sin(2 * pi * i / 8) for i, a in enumerate(alt))
    print(f"One extra expected jump reveals sine moment {asym:.9g}")
    assert abs(asym) > 1 / 3000


def scan():
    # Direct finite minimization of the first two relative phases when the
    # first phase wraps exactly. Higher modes are still included in the norm.
    from math import ceil, cos

    for n in (5, 7, 8, 10):
        s = phase(1, 1, n)
        c2 = 1 - cos(4 * pi / n)
        for T in (200, 400, 800):
            # Coefficients divided by exp(-c2*T) to avoid underflow.
            out = []
            for m in range(ceil(T * s / (8 * pi)), int(T * s / (2 * pi)) + 1):
                bias = 2 * pi * m / s
                x = 0
                for k in range(2, (n + 1) // 2):
                    c = 1 - cos(2 * pi * k / n)
                    x += 8 * exp(-2 * (c - c2) * T) * sin(bias * phase(k, 1, n) / 2) ** 2
                out.append(sqrt(x) * T)
            q = min(out)
            print(f"n={n} T={T} achievable Fourier difference × T × exp(c₂T) {q:.7g}")
            assert 0.01 < q < 250


def main():
    assert __debug__
    count = sum(inventory((n,), True) for n in range(3, 20))
    count += sum(inventory((n,), False) for n in range(20, 52))
    print(f"exact ring support tests {count}")
    more = sum(
        inventory(g, True)
        for g in [(2, 3), (3, 3), (3, 4), (3, 5), (4, 4), (4, 5), (5, 5), (2, 2, 3)]
    )
    print(f"exact product-group support tests {more}")
    for d in range(3, 10001):
        m = next(a for a in range((d - 1) // 2, 0, -1) if gcd(a, d) == 1)
        assert m == last(d) and 6 * m >= d and (6 * m == d) == (d == 6)
    print("sharp generator-radius checks through order 10,000")
    bounds()
    scan()
    hidden()
    near()


if __name__ == "__main__":
    main()
