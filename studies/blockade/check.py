"""Exact shell sums and a separate PXP configuration-space calculation. Python 3.12."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import pairwise
from math import comb, pi, sqrt


def zigzag(limit):
    # Zigzag permutations, recurrence from 2 f'=1+f^2.
    a = [1, 1]
    for n in range(1, limit):
        a.append(sum(comb(n, j) * a[j] * a[n - j] for j in range(n + 1)) // 2)
    return a


def open_table(length):
    # Integer tiling weights (n!)^2 times products of squared domain probabilities.
    m = length // 2
    z = zigzag(length)
    W = [[0] * (length + 1) for _ in range(m + 1)]
    D = [[0] * (length + 1) for _ in range(m + 1)]
    B = [[0] * (length + 1) for _ in range(m + 1)]
    W[0][0] = 1
    for c in range(1, m + 1):
        for n in range(2 * c):
            W[c][n] = W[c - 1][n]
            D[c][n] = D[c - 1][n] + W[c - 1][n]
            for r in range(1, min(c, (n + 1) // 2) + 1):
                f = 2 * r - 1
                k = n - f
                if k > 2 * (c - r):
                    continue
                g = W[c - r][k]
                if not g:
                    continue
                s = (z[f] * comb(n, f)) ** 2
                W[c][n] += s * g
                B[c][n] += s * g
                D[c][n] += s * (D[c - r][k] + B[c - r][k] - ((r - 1) + (r == 1)) * g)
    N = W[m].copy()
    diag = [a + b for a, b in zip(D[m], B[m])]
    for n in range(2, length + 1):
        for r in range(1, n // 2 + 1):
            k = n - 2 * r
            s = (z[2 * r] * comb(n, 2 * r)) ** 2
            N[n] += s * W[m - r][k]
            diag[n] += s * (D[m - r][k] + B[m - r][k] - r * W[m - r][k])
    return N, diag


def leakage(N, diag):
    hops = [Q(b, a) for a, b in pairwise(N)]
    return [u - v - Q(d, n) for u, v, d, n in zip([*hops, 0], [0, *hops], diag, N)]


def direct(L, cycle):
    # Traverse the full Hilbert space by bit flips. No tile or commutator formula here.
    zero = sum(1 << j for j in range(0, L, 2))
    layers = [{zero: 1}]
    out = [Q(0)]
    for n in range(1, L + 1):
        forward = defaultdict(int)
        backward = defaultdict(int)
        for step, source, destination in ((1, layers[-1], forward), (-1, forward, backward)):
            for mask, npaths in source.items():
                for j in range(L):
                    target = mask ^ (1 << j)
                    if target & (target >> 1):
                        continue
                    if cycle and target & 1 and target & (1 << (L - 1)):
                        continue
                    if (target ^ zero).bit_count() - (mask ^ zero).bit_count() == step:
                        destination[target] += npaths
        old = sum(x * x for x in layers[-1].values())
        new = sum(x * x for x in forward.values())
        out.append(Q(sum(x * x for x in backward.values()), new) - Q(new, old))
        layers.append(forward)
    return [sum(x * x for x in layer.values()) for layer in layers], out


def cyclic_table(L):
    # Independent ordered sequences with a marked tile boundary for cyclic enumeration.
    # At least two tiles for n<=L-3, enough for all moments tested here.
    M = L // 2
    z = zigzag(L)
    words = defaultdict(int)
    words[0, 0, 0, False, False, 0] = 1
    N = [Q(0) for _ in range(L - 2)]
    diag = [Q(0) for _ in N]
    while words:
        newer = defaultdict(int)
        for (m, n, k, first, last, d), count in words.items():
            if m == M:
                if n < len(N):
                    N[n] += Q(M * count, k)
                    diag[n] += Q(M * count * (d + int(first and last)), k)
                continue
            for r in range(M - m + 1):
                rod = r > 0
                f = 2 * r - 1 if rod else 0
                w = (z[f] * comb(n + f, f)) ** 2
                inc = -(r - 1) - (r == 1) + last if rod else 1
                state = (m + max(r, 1), n + f, k + 1, first if k else rod, rod, d + inc)
                newer[state] += count * w
        words = newer
    return N, diag


def coefficient(rho):
    # Floating evaluation, summing 360 terms of the limiting gas.
    p = [1.0]
    z = zigzag(719)
    fact = 1
    for i in range(1, len(z)):
        fact *= i
        if i % 2:
            p.append(z[i] / fact)

    def eval_gas(lam):
        # lam = (2/pi)^4 * x*y^2. Split off the known exponential weight.
        v = lam * (pi / 2) ** 4
        w = [(a * (pi / 2) ** (2 * r)) ** 2 * lam**r for r, a in enumerate(p) if r]
        total = sum(w)
        y = (total + sqrt(total**2 + 4 * v)) / 2
        x = v / y**2
        a = [b / y for b in w]
        m = x + sum(r * q for r, q in enumerate(a, 1))
        f = sum((2 * r - 1) * q for r, q in enumerate(a, 1))
        return f / (2 * m), x, a, m, y

    lo, hi = 0.0, 0.99
    for _ in range(65):
        lam = (lo + hi) / 2
        if eval_gas(lam)[0] < rho:
            lo = lam
        else:
            hi = lam
    rho0, x, a, m, y = eval_gas(lam)
    assert abs(rho0 - rho) < 1e-13 and lam < 0.85
    var = (
        x * (2 * rho) ** 2 + sum((2 * r - 1 - 2 * rho * r) ** 2 * q for r, q in enumerate(a, 1))
    ) / (2 * m)
    diag = (x - a[0] - sum((r - 1) * q for r, q in enumerate(a, 1)) + sum(a) ** 2) / (2 * m)
    E = (2 * rho - rho * rho / var) / y - diag
    B = rho * rho / y
    lower = y * x**3 * a[0] ** 2 / (180 * m)
    assert E >= lower > 0
    return E, B, lower


def endpoint_tests():
    # Separate the pole of the bulk generating function analytically.
    # Tail of the regular part is O(r^2 / 9^r). These are numerical checks.
    from decimal import Decimal as QD
    from decimal import localcontext

    with localcontext() as ctx:
        ctx.prec = 70
        pi_d = QD("3.141592653589793238462643383279502884197169399375105820974944592307816")
        vc = (pi_d / 2) ** 4
        z = zigzag(101)
        reg = []
        fact = 1
        for j in range(1, len(z)):
            fact *= j
            if j % 2:
                reg.append((QD(z[j]) / fact) ** 2 * vc ** ((j + 1) // 2) - 4)
        W = (sum(reg) - 2) / 4
        assert abs(float(W) - 0.05483351015106533) < 1.0e-14
        for a in (QD("1e-12"), QD("0.999999")):
            geom = 4 * a / (1 - a)
            f0, f1, f2 = (
                v + sum(u * (j**k) * a**j for j, u in enumerate(reg, 1))
                for k, v in enumerate((geom, geom / (1 - a), geom * (1 + a) / (1 - a) ** 2))
            )
            v = vc * a
            y = (f0 + (f0**2 + 4 * v).sqrt()) / 2
            x = v / y**2
            m = x + f1 / y
            rho = 1 - (1 + x) / (2 * m)
            kappa = (4 * rho**2 * x + (4 * (1 - rho) ** 2 * f2 - 4 * (1 - rho) * f1 + f0) / y) / (
                2 * m
            )
            diag = (x - v / y - (m - 1) + (1 - x) ** 2) / (2 * m)
            e = (2 * rho - rho**2 / kappa) / y - diag
            ratio = e * y / rho**2
            endpoint = 8 * W if a > QD(".5") else 8 * rho**2 / 9
            print("normalized relative coefficient vs endpoint law", float(ratio), float(endpoint))
            assert abs(ratio / endpoint - 1) < QD("1e-4")


if __name__ == "__main__":
    assert __debug__
    endpoint_tests()
    for L in range(4, 20, 2):
        N, D = open_table(L)
        N1, actual = direct(L, False)
        assert N == N1 and leakage(N, D) == actual
        N, D = cyclic_table(L)
        N1, actual = direct(L, True)
        assert N == N1[: L - 2] and leakage(N, D)[:-1] == actual[: L - 3]
    print("Direct constrained spin flips agree with exact sums through 18 sites.")
    predictions = {}
    for rho in (0.125, 0.25, 0.5, 0.75, 0.875):
        E, B, lower = coefficient(rho)
        print(
            f"density {rho:.3f}, E/L -> {E:.10f}, relative squared coefficient {E / B:.9f}, bound {lower:.4g}"
        )
        predictions[rho] = E
    for L in (32, 64, 128, 192):
        N, D = open_table(L)
        e = leakage(N, D)
        assert min(e) >= 0 and e[0] == e[1] == 0
        for rho, expected in predictions.items():
            actual = float(e[int(L * rho)]) / L
            print(f"L={L}, density {rho}, E/L = {actual:.9f}, difference {actual - expected:+.3e}")

    assert all(abs(float(e[int(L * rho)]) / L - ee) < 4e-4 for rho, ee in predictions.items())
