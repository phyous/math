"""Algebraic isolation, interval projections, and independent free-boundary checks.

Uses standard Python 3.12. No algebra or Fourier package is needed.
"""

import cmath
import math
from collections import defaultdict
from fractions import Fraction as Q
from itertools import pairwise, product


def add(*ps):
    out = [0] * max(map(len, ps))
    for p in ps:
        for i, x in enumerate(p):
            out[i] += x
    return out


def times(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def polynomial(a, b, g):
    # rho is the ratio of the second and first wavenumbers.
    z = [1 + Q(2 * a * b, a + b), 0, 1 + Q(2, a + b)]
    inner = add([-g * g, 0, 0, 1], times([g * g, -1], z))
    square = times([0, -1, 0, 1], [0, -1, 0, 1])
    raw = add(times(z, times(inner, inner)), times([-((g + 1) ** 4)], square))
    out = [x / raw[-1] for x in raw]
    assert all(x.denominator == 1 for x in out)
    return list(map(int, out))


def irreducible(poly, p):
    # Exhaust every possible monic proper factor up to degree 4 over this small field.
    assert len(poly) == 9 and poly[-1] == 1 and p in (11, 19)
    count = 0
    for degree in range(1, 5):
        for low in product(range(p), repeat=degree):
            count += 1
            a = poly[:]
            for i in range(8, degree - 1, -1):
                k = a[i] % p
                for j, c in enumerate(low):
                    a[i - degree + j] -= k * c
            assert any(x % p for x in a[:degree])
    return count


class Box:
    """Closed rational enclosures, with outward integer square roots."""

    def __init__(self, a, b=None):
        self.lo = Q(a)
        self.hi = Q(a if b is None else b)
        assert self.lo <= self.hi

    def __add__(self, other):
        b = box(other)
        return Box(self.lo + b.lo, self.hi + b.hi)

    __radd__ = __add__

    def __neg__(self):
        return Box(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + -box(other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        b = box(other)
        v = [x * y for x in (self.lo, self.hi) for y in (b.lo, b.hi)]
        return Box(min(v), max(v))

    __rmul__ = __mul__

    def inverse(self):
        assert self.lo * self.hi > 0
        return Box(1 / self.hi, 1 / self.lo)

    def __truediv__(self, other):
        return self * box(other).inverse()

    def __rtruediv__(self, other):
        return self.inverse() * other

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 1
        return self if n == 1 else self * (self ** (n - 1))

    def sqrt(self):
        assert self.lo > 0
        s = 10**30
        return Box(
            Q(math.isqrt(self.lo.numerator * s * s // self.lo.denominator), s),
            Q(math.isqrt(self.hi.numerator * s * s // self.hi.denominator) + 1, s),
        )

    def mid(self):
        assert self.hi - self.lo < Q(1, 10**18)
        return float((self.lo + self.hi) / 2)


def box(x):
    return x if isinstance(x, Box) else Box(x)


def evaluate(poly, r):
    x = 0
    for c in reversed(poly):
        x = x * r + c
    return x


def geometry(a, b, g, prime):
    poly = polynomial(a, b, g)
    tests = irreducible(poly, prime)
    x, y = Q(a), min(Q(b), Q(g * g))
    assert evaluate(poly, x) * evaluate(poly, y) < 0
    for _ in range(94):
        m = (x + y) / 2
        if evaluate(poly, x) * evaluate(poly, m) < 0:
            y = m
        else:
            x = m
    rho = Box(x, y)
    p = (g * g - rho) / (rho**3 - rho)
    fraction = (rho**2 - a * a) / (b * b - a * a)
    assert 0 < p.lo < p.hi < 1 and 0 < fraction.lo < fraction.hi < 1
    z = 1 + Q(2 * a * b, a + b) + (1 + Q(2, a + b)) * rho**2
    assert (1 - p + p * z).lo > 0
    f = z.sqrt() * (1 - p + p * z)
    assert f.lo <= (g + 1) ** 2 <= f.hi
    r = (p / (1 - p)).sqrt()
    om = (r + r**3).sqrt()
    k = r * (1 - fraction).sqrt()
    l = r * fraction.sqrt()
    length = [r, r * rho, r * z.sqrt()]
    harmonics = [1, g, g + 1]
    coupling = Box(0)
    for i, sign in enumerate((1, 1, -1)):
        j, h = (i + 1) % 3, (i + 2) % 3
        u, v, w = length[i], length[j], length[h]
        coupling += sign * harmonics[j] * harmonics[h] * (1 - (v * v + w * w - u * u) / (2 * v * w))
    coupling *= om**2 / 64
    B = rho.sqrt() / g
    C = z.sqrt().sqrt() / (g + 1)
    slope = -coupling * B * C / (2 * om / (8 * r))
    assert coupling.hi < 0 and (1 - B - C).hi < 0
    assert (1 + B - C).lo > 0 and (1 - B + C).lo > 0
    print(f"g={g} polynomial low to high {poly}, tested {tests} factors mod {prime}")
    for title, val in [
        ("rho", rho),
        ("k", k),
        ("l", l),
        ("omega", om),
        ("coupling", coupling),
        ("B", B),
        ("C", C),
        ("slope", slope),
        ("H/epsilon for --", 1 - B - C),
    ]:
        print(f"  {title:<20} {val.mid():.12f}  enclosure width {float(val.hi - val.lo):.3g}")
    return tuple(z.mid() for z in (k, l, om, B, C, slope))


def corrections(a, b, g, geom, sb, sc):
    """Sparse Fourier projection of the original free-boundary equations.
    Eta has real coefficients, bulk Phi equals i times the stored coefficients.
    """
    k, l, om, B, C, slope = geom
    B *= sb
    C *= sc
    slope *= sb * sc
    eta = {}
    phi = {}
    for i, j, h, t in [(1, 1, 1, 1), (a, b, g, B), (1 + a, 1 + b, 1 + g, C)]:
        for x, y, z in product((-1, 1), repeat=3):
            mode = (i * x, j * y, h * z)
            eta[mode] = t / 8
            phi[mode] = h * z * om * t / (8 * math.hypot(i * k, j * l))
    f = defaultdict(float)
    q = defaultdict(float)
    for w, u in phi.items():
        i, j, h = w
        f[w] += slope * h * eta[w]
        q[w] -= slope * h * u
        r = math.hypot(i * k, j * l)
        for z, v in eta.items():
            m, n, o = z
            out = (i + m, j + n, h + o)
            t = math.hypot(m * k, n * l)
            ip = i * m * k * k + j * n * l * l
            f[out] -= (ip + r * r) * u * v
            q[out] += -om * h * r * u * v + 0.5 * (ip - r * t) * u * phi[z]
    # Resolve every nonresonant second harmonic and one component in the kernel.
    A2 = {}
    P2 = {}
    uniform = {}
    projections = []
    for w in f:
        i, j, h = w
        r = math.hypot(i * k, j * l)
        if not r:
            assert abs(f[w]) < 1e-13
            uniform[h] = q[w]
            continue
        z = q[w] - h * om * f[w] / r
        if w in eta:
            projections.append(abs(z))
            A2[w] = 0.0
        else:
            A2[w] = -z / (1 + r * r - (h * om) ** 2 / r)
        P2[w] = (h * om * A2[w] + f[w]) / r
    assert len(projections) == 24 and max(projections) < 1e-13
    return eta, phi, A2, P2, uniform, slope, max(projections)


def evaluate_exact(data, geom, eps, site):
    """Substitute the two-term approximation before expanding in surface height."""
    e, p, e2, p2, uniform, slope, _ = data
    k, l, w = geom[:3]
    om = w + eps * slope
    x, y, t = site
    eta = ex = ey = exx = exy = eyy = et = 0j
    coeff = []
    for i, j, h in e.keys() | e2.keys():
        m = (i, j, h)
        phase = cmath.exp(1j * (x * i + y * j + h * t))
        f = phase * (eps * e.get(m, 0) + eps**2 * e2.get(m, 0))
        r, s = i * k, j * l
        eta += f
        ex += 1j * r * f
        ey += 1j * s * f
        exx -= r * r * f
        eyy -= s * s * f
        exy -= r * s * f
        et += 1j * h * f
        coeff.append((r, s, h, 1j * phase * (eps * p.get(m, 0) + eps**2 * p2.get(m, 0))))
    px = py = pz = pt = 0j
    for r, s, h, c in coeff:
        m = math.hypot(r, s)
        v = c * cmath.exp(m * eta)
        px += 1j * r * v
        py += 1j * s * v
        pz += m * v
        pt += 1j * h * v
    curvature = ((1 + ey**2) * exx - 2 * ex * ey * exy + (1 + ex**2) * eyy) / (
        1 + ex**2 + ey**2
    ) ** 1.5
    f = om * et + px * ex + py * ey - pz
    g = om * pt + (px**2 + py**2 + pz**2) / 2 + eta - curvature
    g -= eps**2 * sum(c * cmath.exp(1j * h * t) for h, c in uniform.items())
    assert abs(f.imag) + abs(g.imag) < 1e-12
    return abs(f) ** 2 + abs(g) ** 2


def run():
    assert __debug__
    sites = [(n * math.sqrt(2), n * math.sqrt(3), n * math.sqrt(5)) for n in range(1, 65)]
    for a, b, g, prime in [(2, 4, 2, 19), (3, 5, 3, 11)]:
        geom = geometry(a, b, g, prime)
        k, l = geom[:2]

        # A rounded geometry is genuinely detuned.
        def frequency(m, n, k=k, l=l):
            r = math.hypot(m * round(k, 6), n * round(l, 6))
            return math.sqrt(r + r**3)

        mismatch = frequency(a, b) - g * frequency(1, 1)
        assert abs(mismatch) > 1e-8
        print(f"  Rounded second frequency mismatch {mismatch:.6g}")
        for sb, sc in product((-1, 1), repeat=2):
            data = corrections(a, b, g, geom, sb, sc)
            errors = [
                math.sqrt(sum(evaluate_exact(data, geom, h, pt) for pt in sites) / len(sites))
                for h in (0.004, 0.002, 0.001)
            ]
            ratios = [x / y for x, y in pairwise(errors)]
            print(
                f"  signs {sb:+d} {sc:+d} kernel defect {data[-1]:.3g} "
                f"residual {errors[-1]:.4g} ratios {ratios[0]:.6f}, {ratios[1]:.6f}"
            )
            assert all(7.7 < r < 8.3 for r in ratios)


if __name__ == "__main__":
    run()
