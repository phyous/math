"""Reflected drift on [0,infinity) as a separate soluble cusp model.

The density follows by differentiating the reflected distribution
P(Y <= y)=Phi((y-b+t)/sqrt(2t))-exp(-y)*Phi((t-b-y)/sqrt(2t)).
Stationary probability has density exp(-y). The process retains all
paths hitting the boundary. No spectral or Gaussian fit is used.
"""

import itertools
from math import erfc, exp, expm1, fsum, log, log1p, pi, sqrt


def phi(z):
    return erfc(-z / sqrt(2)) / 2


def integral(f, nodes, n):
    def block(u, v):
        step = (v - u) / n
        return step * fsum(f(u + (i + 0.5) * step) for i in range(n))

    seq = sorted(set(nodes))
    return fsum(block(u, v) for u, v in itertools.pairwise(seq))


def density_weighted(b, t, p, y):
    # Density difference in dy, multiplied by exp((1-1/p)y).
    a = 1 - 1 / p
    center = b + (2 * a - 1) * t
    first = exp(a * (b - t / p) - (y - center) ** 2 / (4 * t)) / sqrt(4 * pi * t)
    return first * (1 + exp(-b * y / t)) - exp(-y / p) * phi((b + y - t) / sqrt(2 * t))


def norm(b, t, p, n=2048):
    dev = sqrt(2 * t)
    c = b + (1 - 2 / p) * t
    pts = [0, 2, 20, 70 * p, max(80 * p, c + 12 * dev, 12 * dev)]
    pts += [max(0, c + j * dev) for j in [-12, -4, -1, 0, 1, 4, 12]]
    return integral(lambda y: abs(density_weighted(b, t, p, y)) ** p, pts, n) ** (1 / p)


def model(b, t, p):
    a = 1 - 1 / p
    return exp(a * (b - t / p - 0.5 * log(4 * pi * t)) - 0.5 * log(p) / p)


def moment_excess(b, t, eta):
    # Compute (integral f^(1+eta)-1)/eta, including the eta=0 limit.
    # Use the original Gaussian and log-sum-exp at every point.
    dev = sqrt(2 * t)

    def integrand(y):
        gauss = (
            -((y - b + t) ** 2) / (4 * t)
            - 0.5 * log(4 * pi * t)
            + log1p(exp(-b * y / t))
        )
        bg = phi((t - b - y) / dev)
        rel = gauss + y
        if rel > 0:
            value = rel + log1p(bg * exp(-rel))
        elif bg > 0:
            value = log(bg + exp(rel))
        else:
            value = rel
        density = exp(gauss) + exp(-y) * bg
        return density * (value if eta == 0 else expm1(eta * value) / eta)

    center = b + (1 - 2 / (1 + eta)) * t
    pts = [0, 2, 20, 80, 14 * dev]
    pts.extend(max(0, center + j * dev) for j in [-12, -3, 0, 3, 12])
    return integral(integrand, pts, 4096)


def fixed_order():
    orders = [1.25, 1.5, 2, 3, 5]
    for b in [64, 256, 1024, 4096]:
        err = []
        for p in orders:
            for c in [-3, 0, 3]:
                t = p * (b - 0.5 * log(b)) + c
                exact = norm(b, t, p)
                err.append(abs(exact / model(b, t, p) - 1))
                assert abs(exact - norm(b, t, p, 4096)) < 5e-6
        print(f"Power profiles at b={b}. Largest relative error {max(err):.6g}")
        if b == 4096:
            assert max(err) < 1e-7


def tv():
    for b in [256, 1024, 4096, 16384]:
        e = []
        for s in [-1, 0, 1]:
            t = b + s * sqrt(2 * b)
            d = norm(b, t, 1, 4096) / 2
            pred = phi((b - 0.5 * log(b) - t) / sqrt(2 * t))
            e.append(sqrt(b) * abs(d - pred))
        print(f"TV at b={b}. Max error times sqrt(b) {max(e):.6g}")
        assert max(e) < 1


def near_one():
    # Select time by z, keeping the normalization exactly T=t.
    for b in [1e4, 1e6, 1e8]:
        z = sqrt(log(b) - 2 * log(log(b)) - log(pi))
        t = ((z + sqrt(z * z + 2 * b)) / sqrt(2)) ** 2
        sd = sqrt(2 * t)
        for r in [0, 0.4, 1, 1.5]:
            k = r * z
            eta = k / (sd - k)
            result = moment_excess(b, t, eta)
            if eta:
                logw = eta * (b - t / (1 + eta) - 0.5 * log(t))
                pred = (exp(logw) * phi(k - z) - phi(-z)) / eta
            else:
                pred = sd * (exp(-z * z / 2) / sqrt(2 * pi) - z * phi(-z))
            print(
                f"b={b:.0f}, k/z={r:.1f}, scaled excess {result:.7g}, estimate {pred:.7g}"
            )
            if b == 1e8:
                assert abs(result / pred - 1) < 0.02


if __name__ == "__main__":
    fixed_order()
    tv()
    near_one()


def times():
    # Threshold times for the public chart. p=1 uses total variation.
    b = 256
    for p in [1, 1.25, 1.5, 2, 3, 5]:
        lo, hi = p * b - 26, p * b + 80
        target = 0.2 if p == 1 else 0.1
        for _ in range(16):
            mid = (lo + hi) / 2
            if norm(b, mid, p, 1024) > target:
                lo = mid
            else:
                hi = mid
        assert norm(b, lo - 0.01, p, 4096) > target > norm(b, hi + 0.01, p, 4096)
        print(f"Order {p:g} crosses between {lo - 0.01:.3f} and {hi + 0.01:.3f}")


if __name__ == "__main__":
    times()
