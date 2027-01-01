# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0"]
# ///
"""Ford disks. Direct chords, independent divisor averages and the frequency sum."""

from fractions import Fraction as F
from math import cos, fsum, gcd, pi, prod, sqrt, tau

U = [F(1, 2), F(-7, 8), F(7, 16), F(-1, 16)]
D = [1, F(-4, 3), 0, 0, 0]
G = [0, F(-8, 3), F(32, 3), F(-40, 3), F(16, 3)]


def primitive_matrix():
    # Work at the prime 2 before reducing the dilation frequencies. The
    # squarefree divisor may use a single 2 or none, with opposite signs.
    filt = [F(1, 16)]
    for root in (1, 2, 4):
        old = filt
        filt = [F(0)] * (len(old) + 1)
        for j, c in enumerate(old):
            filt[j] += root * c
            filt[j + 1] -= c
    assert filt == U, "Mellin filter expansion"

    def amplitude(q, coefficients):
        return sum(
            sign * F(q * q, d * d) * c
            for j, c in enumerate(coefficients)
            for d, sign in ((1, 1), (2, -1))
            if (2**j * d) % q == 0
        ) / (1 - F(1, 4))

    # For a pure power of two denominator q, split the numerator into
    # its odd part and a power 2^k. Each shell has relative mass 2^(-3k).
    # If only k=0 survives, its share is the reciprocal of the full sum.
    def mass(q):
        ratio = F(1, 2**3)
        return 1 - ratio if gcd(2, q) > 1 else F(1)

    acc = [F()] * 3
    for v in range(7):
        q = 2**v
        a, b = amplitude(q, [1]), amplitude(q, filt)
        assert a == (D[v] if v < len(D) else 0) and b == (G[v] if v < len(G) else 0), (
            "primitive divisor weights"
        )
        for i, w in enumerate((a * a, a * b, b * b)):
            acc[i] += mass(q) * w / q
    # Also compute the proportion by direct summation over raw numerators.
    n = 2**15
    share = fsum(1 / k**3 for k in range(1, n + 1) if gcd(k, 16) == 1) / fsum(
        1 / k**3 for k in range(1, n + 1)
    )
    assert abs(share - float(mass(16))) < 1 / n**2, "primitive numerator mass"
    return tuple(acc)


def local():
    primitive = primitive_matrix()
    for v in range(12):
        # Coefficient from a dilation, after reducing its rational frequency.
        got = sum(
            b * 4 ** min(v, j) * D[min(2, max(v - j, 0))] for j, b in enumerate(U)
        )
        assert got == (G[v] if v < len(G) else 0)

    def bracket(a, b):
        return a[0] * b[0] + F(7, 8) * sum(F(a[i] * b[i], 2**i) for i in range(1, 5))

    aa, ab, bb = bracket(D, D), bracket(D, G), bracket(G, G)
    assert (aa, ab, bb) == primitive, "matrix from primitive numerator shells"
    assert (aa, ab, bb) == (F(16, 9), F(14, 9), F(49))
    assert ab > 0 and 36 * ab**2 == aa * bb
    print("local matrix", str(aa), str(ab), str(bb), "limiting correlation 1/6")

    # Derive the multiplier separately from powers of a prime in the shift.
    for p in (2, 3, 5, 17):
        localweight = (1 - F(1, p)) * (
            1 + (1 - F(1, p**3)) / (p * (1 - F(1, p**2)) ** 2)
        )
        assert 0 < localweight and abs(localweight - 1) <= F(2, p**2)


def tables(n):
    phi = list(range(n + 1))
    mu = [1] * (n + 1)
    inv = [1.0] * (n + 1)
    primes = []
    for p in range(2, n + 1):
        if phi[p] != p:
            continue
        primes.append(p)
        for j in range(p, n + 1, p):
            phi[j] -= phi[j] // p
            mu[j] *= -1
            inv[j] /= 1 - 1 / p**2
        for j in range(p * p, n + 1, p * p):
            mu[j] = 0
    return phi, mu, inv, primes


def ramanujan(q):
    # Sum over the primitive numerator classes, without complex arithmetic.
    def single(d):
        # Construct the cycle sum for small denominators via direct roots of unity.
        return sum(cos(tau * j * d / q) for j in range(q) if gcd(j, q) == 1)

    return single


def independent(phi, mu, inv):
    # Finite real cycles give the frequency of truncated divisor weights.
    for q in range(1, 49):
        test = ramanujan(q)
        for d in range(1, 29):
            exact = sum(
                e * mu[q // e] for e in range(1, q + 1) if not q % e and not d % e
            )
            assert abs(test(d) - exact) < 3e-11
        for j in range(4):
            g = gcd(q, 2**j)
            m = q // g
            # Direct sum over all multiples, compared with a coprime Euler product.
            lim = len(phi) - 1
            left = (
                q
                * q
                * sum(mu[d] / d**2 for d in range(1, lim + 1) if (2**j * d) % q == 0)
            )
            right = g * g * mu[m] * inv[m] * 6 / pi**2
            assert abs(left - right) <= g * g / (lim // m)
    for n in range(1, 150):
        assert phi[n] == sum(gcd(n, j) == 1 for j in range(1, n + 1))
        assert F(phi[n], n) == sum(F(mu[j], j) for j in range(1, n + 1) if not n % j)


def spectral(mu, inv, H, A, Q):
    pairs = [[0.0, 0.0, 0.0] for _ in H]
    for q in range(1, Q + 1):
        v = (q & -q).bit_length() - 1
        m = q >> v
        if v > 4 or not mu[m]:
            continue
        u = mu[m] * inv[m] * 6 / pi**2
        d, g = u * float(D[v]), u * float(G[v])
        terms = [0.0] * len(H)
        for a in range(1, A + 1):
            if gcd(a, q) != 1:
                continue
            w = 1 / (a**3 * pi * pi * q)
            for i, h in enumerate(H):
                terms[i] += w * (1 - cos(tau * ((a * h) % q) / q))
        for row, t in zip(pairs, terms):
            row[0] += d * d * t
            row[1] += d * g * t
            row[2] += g * g * t
    return pairs


def scans(phi, X, substeps, H):
    # No use of mu, frequencies, or Bessel functions in the forward model.
    def density(z):
        return (
            2
            / z**2
            * fsum((phi[i] / i) * sqrt((z - i) * (z + i)) for i in range(1, int(z) + 1))
            - 3 / pi
        )

    # An integer displacement makes every endpoint appear on a cell boundary.
    # In each cell square the integration variable to remove the square root.
    positive = {
        4: [
            (0.3399810435848563, 0.6521451548625461),
            (0.8611363115940526, 0.3478548451374538),
        ],
        6: [
            (0.2386191860831969, 0.4679139345726910),
            (0.6612093864662645, 0.3607615730481386),
            (0.9324695142031521, 0.1713244923791703),
        ],
    }
    nodes = [
        ((1 + s * t) ** 2 / 4, (1 + s * t) * w / 2)
        for t, w in positive[substeps]
        for s in (-1, 1)
    ]
    assert all(
        abs(sum(w * x**a for x, w in nodes) - 1 / (a + 1)) < 1e-14
        for a in range(substeps)
    )
    rows = []
    for i in range(substeps * (X + max(H))):
        x = X + i // substeps + nodes[i % substeps][0]
        ds = [density(x / 2**j) for j in range(4)]
        rows.append((ds[0], sum(float(b) * d for b, d in zip(U, ds))))
    out = []
    for h in H:
        data = [0.0, 0.0, 0.0]
        for i in range(X * substeps):
            x = X + i // substeps + nodes[i % substeps][0]
            y = rows[i + h * substeps]
            d, g = (x**1.5 * (y[j] - rows[i][j]) for j in range(2))
            wt = nodes[i % substeps][1]
            data[0] += wt * d * d
            data[1] += wt * d * g
            data[2] += wt * g * g
        out.append([t / X for t in data])
    return out


def fast(phi, X, substeps, H, nterms=40):
    # Each new chord is a convolution with a square-root kernel. Expansion of
    # sqrt(1-t/(2x)) keeps t/(2x) <= 1/2 on the causal part of the sum.
    import numpy as np
    from numpy.fft import irfft, rfft

    lim = 2 * X + max(H)
    L = 1 << (2 * lim - 1).bit_length()
    impulses = np.zeros((2, lim))
    r = np.array(phi[1:lim], dtype=np.float64) / np.arange(1, lim)
    impulses[0, 1:] = r
    for j, u in enumerate(U):
        dest = impulses[1, 1 << j :: 1 << j]
        dest[:] += float(u) * (1 << j) * r[: len(dest)]
    B = rfft(impulses, n=L)
    points, weights = np.polynomial.legendre.leggauss(substeps)
    out = np.zeros((len(H), 3))
    for p, w in zip(points, weights):
        u = (1 + p) / 2
        t = np.arange(lim) + u * u
        x = t[X:]
        kernel = np.sqrt(t)
        scale = np.ones_like(x)
        s = np.zeros((2, len(x)))
        for j in range(nterms):
            A = rfft(kernel, n=L)
            s += irfft(A * B, n=L)[:, X:lim] * scale
            scale *= (j - 0.5) / (j + 1) * (lim / (2 * x))
            kernel *= t / lim
        s *= 2 * np.sqrt(2)
        for idx, h in enumerate(H):
            d, g = s[:, h : h + X] * (x[:X] / x[h : h + X]) ** 1.5 - s[:, :X]
            out[idx] += (
                w * u * np.array([np.mean(d * d), np.mean(d * g), np.mean(g * g)])
            )
    return out


def main():
    local()
    H = [1, 4, 12]
    phi, mu, inv, primes = tables(65560)
    independent(phi, mu, inv)
    # An approximation, not interval arithmetic. Vary both cutoffs.
    low = spectral(mu, inv, H, 64, 8192)
    high = spectral(mu, inv, H, 128, 32768)
    direct = scans(phi, 1024, 4, H)
    fine = scans(phi, 1024, 6, H)
    a = fast(phi, 1024, 6, H)
    b = fast(phi, 32768, 6, H)
    for h, lo, hi, d, f, small, big in zip(H, low, high, direct, fine, a, b):
        print("h", h)
        for tag, row in zip(
            ("truncated spectrum", "direct chords", "X=32768"), (hi, f, big)
        ):
            print(
                tag,
                *(f"{v:.7f}" for v in row),
                "corr",
                round(row[1] / sqrt(row[0] * row[2]), 5),
            )
        assert all(abs(x - y) < 0.0015 for x, y in zip(lo, hi))
        print("mesh check", max(abs(x - y) for x, y in zip(d, f)))
        assert all(abs(x - y) < 0.0005 for x, y in zip(d, f))
        print("FFT error", max(abs(x - y) for x, y in zip(small, f)))
        assert all(abs(x - y) < 1e-7 for x, y in zip(small, f))
        assert max(abs(x - y) for x, y in zip(hi, big)) < 0.002
        if h == 12:
            assert abs(f[1] - hi[1]) > 0.02 and abs(big[1] - hi[1]) < 0.001
        assert hi[0] * hi[2] > hi[1] ** 2
    # Recompute mean slope. Tail of the zeta(3) sum is below 1/(2*32768^2).
    z3 = fsum(1 / a**3 for a in range(1, 32769))
    c = (
        z3
        / (2 * (pi**2 / 6) ** 2)
        * prod(
            (1 - 1 / p) * (1 + (1 - 1 / p**3) / (p * (1 - 1 / p**2) ** 2))
            for p in primes
            if 32768 >= p > 2
        )
    )
    print(
        "logarithmic slopes, Euler product through 32768",
        *(round(c * b / pi**2, 8) for b in (16 / 9, 14 / 9, 49)),
    )


if __name__ == "__main__":
    main()
