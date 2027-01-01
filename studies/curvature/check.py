# /// script
# requires-python = ">=3.12"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Interval verification for weak shears. Run with uv run check.py.

The first check differentiates the squared inviscid equation under
rotation of the unit normal with p' = (-p_2,p_1). The second constructs
finite Fourier polynomials and bounds a polynomial residual of degree six
by its full coefficient l1 norm. The initial guesses are immaterial.
"""

from flint import arb, acb, acb_poly, ctx
from collections import defaultdict


class Jet:
    def __init__(self, v=0, d=0):
        self.v = arb(v)
        self.d = arb(d)

    def __add__(self, x):
        if not isinstance(x, Jet):
            x = Jet(x)
        return Jet(self.v + x.v, self.d + x.d)

    __radd__ = __add__

    def __neg__(self):
        return Jet(-self.v, -self.d)

    def __sub__(self, x):
        return self + (-x)

    def __mul__(self, x):
        if not isinstance(x, Jet):
            x = Jet(x)
        return Jet(self.v * x.v, self.v * x.d + self.d * x.v)

    __rmul__ = __mul__

    def __truediv__(self, x):
        if not isinstance(x, Jet):
            x = Jet(x)
        q = self.v / x.v
        return Jet(q, (self.d - x.d * q) / x.v)

    def __repr__(self):
        return f"({self.v.str(12)}, {self.d.str(12)})"


def formal(A=2, B=3):
    a, b, h = arb(2).sqrt(), arb(3).sqrt(), arb(6).sqrt()
    p = (Jet(a, -b), Jet(b, a))
    c = [Jet(h)]
    g = [{}]
    f = {
        (1, 0): Jet(arb(A) / 2),
        (-1, 0): Jet(arb(A) / 2),
        (0, 1): Jet(arb(B) / 2),
        (0, -1): Jet(arb(B) / 2),
    }
    for n in range(1, 5):
        t = defaultdict(Jet)
        for i in range(1, n):
            t[(0, 0)] += c[i] * c[n - i]
            for (x, y), (u, v) in g[i].items():
                for (X, Y), (U, V) in g[n - i].items():
                    t[(x + X, y + Y)] -= u * U + v * V
        if n == 2:
            for (x, y), r in f.items():
                for (X, Y), R in f.items():
                    t[(x + X, y + Y)] += r * R
        for k, r in f.items():
            t[k] -= c[n - 1] * r * 2
        c.append(-t.pop((0, 0), Jet()) / (h * 2))
        g.append({})
        for (x, y), r in t.items():
            w = r / ((p[0] * x + p[1] * y) * 2)
            g[-1][(x, y)] = (w * x, w * y)
    print("amplitudes, speed and angular coefficients", A, B, c)
    return c


I = acb(0, 1)


def bound(d, delta, N, M):
    p, q, h = arb(2).sqrt(), arb(3).sqrt(), arb(6).sqrt()
    c = h.mid()
    # Flatten mode (x,y) at grade n to n*e+x+B*y.
    # All products have grade <= 6, so the base B keeps every
    # represented frequency unique, even at the highest degree.
    B = 12 * N + 1
    e = N * (B + 1)
    offsets = [
        (N + x + (N + y) * B, x, y)
        for y in range(N + 1)
        for x in range(-N, N + 1)
        if (y > 0 or x > 0) and abs(x) + abs(y) <= N
    ]
    Z = acb_poly()
    for i, x, y in offsets:
        beta = (p * x + q * y) / h
        alpha = x * x + y * y - beta * beta
        Z[i] = 1 / (2 * h**5 * (I * beta + d * alpha))

    def build(v):
        a, b, r, s, t = [acb_poly() for _ in range(5)]
        a[e], b[e] = p, q
        for i, x, y in offsets:
            for poly, co in [
                (a, I * x),
                (b, I * y),
                (r, -x * x),
                (s, -x * y),
                (t, -y * y),
            ]:
                poly[i] = co * v[i]
                poly[2 * e - i] = poly[i].conjugate()
        aa = a * a
        bb = b * b
        aa[2 * e] += 1
        bb[2 * e] += 1
        W = aa + bb
        W[2 * e] -= 1
        J = bb * r + aa * t - 2 * a * b * s
        D = acb_poly()
        D[e] = c
        for i in [e - 1, e + 1, e - B, e + B]:
            D[i] = -delta * (arb(1) if abs(i - e) == 1 else arb(3) / 2)
        F = D * W + d * J
        R = W**3 - F * F
        return R, J

    v = acb_poly()
    for j in range(M + 1):
        R, J = build(v)
        if j == M:
            err = sum(map(abs, R.coeffs()), arb(0))
            print("d, residual norm", d.str(4), err.str(6), flush=True)
            assert err.is_finite()
            assert c > 5 * delta + d * sum(map(abs, J.coeffs()), arb(0))
            return c + arb(0, err.upper())
        # Take midpoints only when building a new trial. Conjugate
        # symmetry is imposed exactly before computing each residual.
        c = (c + R[6 * e].real / (2 * h**5)).mid()
        for i, x, y in offsets:
            v[i] = (v[i] - R[5 * e + i] * Z[i]).mid()


def three_waves():
    """Cubic response from a Fourier solution of the invariant-density equations."""
    a, b, h = arb(2).sqrt(), arb(3).sqrt(), arb(6).sqrt()
    rp = lambda x: a * x[0] + b * x[1]
    pair = lambda u, v: u[0] * v[0] + u[1] * v[1]
    modes = [(s * x, s * y) for s in [-1, 1] for x, y in [(1, 0), (0, 1), (1, 1)]]
    D = B = arb(0)
    for k in modes:
        r = rp(k)
        nk = pair(k, k)
        alpha = nk - (r / h) ** 2
        B += alpha**3 * h / (8 * r**2)
        forcing = density = arb(0)
        for j in modes:
            l = (k[0] - j[0], k[1] - j[1])
            if l not in modes:
                continue
            forcing += (pair(j, l) - rp(j) * rp(l) / h**2) / 8
            density += pair(j, j) * pair(l, l) / (4 * rp(j))
        # Imaginary coefficients of Δu₂ and m₁ Δu₁. Multiply by
        # f_{-k} = -i r/(2h) and divide the sum by h.
        D += r * (nk * forcing / r + density) / (2 * h**2)
    assert abs(D - (17 - 5 * h) / 144) < arb("1e-50")
    assert abs(B - (2095 * h - 5106) / 216) < arb("1e-50")
    print("maximum and crossing ratios", (D / (2 * B)).str(14), (D / B).str(14))


def main():
    ctx.prec = 236
    three_waves()
    c = formal()
    assert 0 in c[2].d and 0 in c[3].d
    assert -361 < c[4].d < -360
    u = formal(1, 1)
    assert arb("0.41") < u[2].d < arb("0.42")
    a = arb("1e-6")
    d = arb("1e-20")
    c0 = bound(arb(0), a, 11, 14)
    cd = bound(d, a, 11, 14)
    c1 = bound(arb(1), a, 5, 7)
    assert c0 > cd > c1 > arb(6).sqrt()
    for t, w in [(d, cd), (arb(1), c1)]:
        observed = (c0 - w) / (a * t) ** 2
        leading = (16 / (3 + 4 * t * t) + (arb(9) / 2) / (2 + t * t)) / (
            2 * arb(6).sqrt()
        )
        print(
            "normalized loss",
            observed.str(14),
            "relative error",
            (observed / leading - 1).str(4),
        )
        assert abs(observed / leading - 1) < arb("1e-6")
    print("loss at 1e-20", (c0 - cd).str(16))


if __name__ == "__main__":
    main()
