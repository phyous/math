"""Independent finite calculations for crease recovery. Standard Python 3.10+."""

from fractions import Fraction as F
from math import comb, hypot, pi, sin, cos, sqrt


def bernstein(power):
    """Supremum bounds on the first six derivatives (starting at zero)
    of x^power (1-x^2)^6 on [-1,1]. Elevate to degree 100 exactly."""
    n = 100
    z = []
    for i in range(n + 1):
        # x=2t-1=t-(1-t). Multiply by (t+(1-t))^(n-12-power).
        num = sum(
            (-1) ** (power - j) * comb(power, j) * comb(n - 12 - power, i - 6 - j)
            for j in range(power + 1)
            if i >= 6 + j
        )
        z.append(F((4**6) * num, comb(n, i)))
    bounds = []
    for j in range(6):
        bounds.append(max(map(abs, z)))
        z = [(b - a) * F(n - j, 2) for a, b in zip(z, z[1:])]
    return bounds


def blind_grid():
    # Model (18) at zero offset and both signs of (19), k=5.
    # A missing central tilt happens for the midpoint grid at every latitude.
    c = F(1, 32)
    a, b = bernstein(2), bernstein(0)
    print(
        "r, s columns, change in min curvature / 2, allowed error, J/pi bracket, numerical J/pi"
    )
    for k in range(3, 8):
        r = F(1, 2**k)
        h = 8 * r**3
        n = 2 / h
        assert n.denominator == 1 and n % 2 == 0
        norms = {
            (i, j): c / 2 * r ** (5 - i - j) * a[i] * b[j]
            for i in range(6)
            for j in range(6 - i)
        }
        assert max(norms.values()) < 100
        # Perturbation of Hessian D²A. Base diagonal 6,2.
        assert norms[4, 0] + norms[3, 1] < 1
        assert norms[3, 1] + norms[2, 2] < 1
        assert norms[1, 0] < F(1, 8)
        # For each v with a nonzero bump, |p|≤r implies |s|<h/2
        # at stationarity. Therefore no grid minimizer ever sees the bump.
        assert 2 * r**3 + norms[1, 0] < h / 2
        mu = c * r**3
        # Negative sign gives crease. At zero tilt the positive minimum p
        # solves p²+v² = mu (1−x²)^5 (1−7x²) (1−z²)^6,
        # x=p/r, z=v/r. Its disk lies between the given radii by Bernoulli.
        assert mu / r**2 < F(1, 12)
        low = mu / (1 + 12 * c * r)
        # On the axis p=0 the endpoint v solves
        # v²=mu*(1−(v/r)^2)^6. Check the exact inequality by bisection.
        y = F(0)
        upper = mu
        for _ in range(30):
            mid = (y + upper) / 2
            if mid < mu * (1 - mid / r**2) ** 6:
                y = mid
            else:
                upper = mid
        assert low < y < mu
        # Independent polar boundary quadrature. The conformal metric
        # cancels exactly for the straight crease. J equals hidden area.
        v2 = []
        m = 240
        for j in range(m):
            u = cos(2 * pi * (j + 0.5) / m) ** 2
            lo, hi = 0.0, 1.0
            cr = float(c * r)
            for _ in range(48):
                t = (lo + hi) / 2
                x = cr * t * u
                z = cr * t * (1 - u)
                if t < (1 - x) ** 5 * (1 - 7 * x) * (1 - z) ** 6:
                    lo = t
                else:
                    hi = t
            v2.append(lo)
        jbar = float(mu) * sum(v2) / m
        assert float(low) < jbar < float(mu)
        print(
            r,
            int(n),
            float(mu),
            f"{float(norms[0, 0]):.9g}",
            float(low),
            float(mu),
            jbar,
        )


def sheared_material():
    # Phi = (p−L v)^4/4 + (v²−d²)(p−L v)²/2 − b v p − K v²/2.
    # q=(p,Phi_v) parametrizes initial material. Integrate area of its
    # image of the oval boundary, independently of integrating −Phi_vv.
    K = 10
    n = 8192
    maxerr = 0
    for L in (-0.125, 0.0625, 0.125):
        for b in (-0.125, 0, 0.175):
            for d in (0.025, 0.04, 0.08):
                points = []
                for j in range(n):
                    t = 2 * pi * j / n
                    v, x = d * sin(t), d * cos(t)
                    p = x + L * v
                    y = -L * (x**3 + (v * v - d * d) * x) + v * x * x - b * p - K * v
                    points.append((p, y))
                area = (
                    abs(
                        sum(
                            p * yy - y * pp
                            for (p, y), (pp, yy) in zip(points, points[1:] + points[:1])
                        )
                    )
                    / 2
                )
                expected = pi * d * d * (K - d * d / 4)
                maxerr = max(maxerr, abs(area / expected - 1))
                # Shoot the two exposed Lagrangian endpoints to the same
                # Eulerian location. Compare gradient jump times arc speed.
                for j in range(1, 40):
                    v = d * (j - 20) / 21
                    u = sqrt(d * d - v * v)
                    s = b * v
                    val = []
                    for x in (-u, u):
                        p = x + L * v
                        y = (
                            -L * (x**3 + (v * v - d * d) * x)
                            + v * x * x
                            - b * p
                            - K * v
                        )
                        cost = (
                            x**4 / 4
                            + (v * v - d * d) * x * x / 2
                            - b * v * p
                            - K * v * v / 2
                            + s * p
                        )
                        assert abs(x**3 + (v * v - d * d) * x - b * v + s) < 1e-13
                        val.append((cost, p, y))
                    assert abs(val[0][0] - val[1][0]) < 1e-13
                    jump = hypot(val[1][1] - val[0][1], val[1][2] - val[0][2])
                    assert abs(jump * hypot(1, b) - 2 * u * (1 + b * b)) < 1e-13
    assert maxerr < 1.1e-7
    print(
        "27 material polygons, 1053 paired rays, largest relative polygon error", maxerr
    )


def solve(lam, a, x):
    # Direct minimization of lam*p^4/4 − a*p²/2 + x*p
    # by choosing the physical side and bracketing its outer stationary point.
    if x == 0:
        p = sqrt(max(a, 0) / lam)
    else:
        p = 0.0
        q = 1.0
        while lam * q**3 - a * q < abs(x):
            q *= 2
        for _ in range(78):
            mid = (p + q) / 2
            if lam * mid**3 - a * mid - abs(x) < 0:
                p = mid
            else:
                q = mid
        p = -p if x > 0 else p
    return lam * p**4 / 4 - a * p * p / 2 + x * p


def response(t):
    # Newton from above for the positive solution of q³−tq=1
    q = 1 + sqrt(max(t, 0))
    for _ in range(18):
        q -= (q**3 - t * q - 1) / (3 * q * q - t)
    return 2 * q - 1 / (2 * q * q) if t > 0 else q + q**4 / 2


def invert():
    # Blind to the calibration in the estimation step.
    def ratio(t):
        return response(t) / response(t / 4)

    err = 0
    count = 0
    for lam in (0.5, 1.0, 2.0):
        for a in (-0.03, -0.01, 0, 0.005, 0.02):
            for h in (0.0001, 0.001, 0.006):

                def measure(x):
                    return solve(lam, a, x) + 0.125 * x - 0.0003

                def gap(h):
                    return (2 * measure(0) - measure(-h) - measure(h)) / h ** (4 / 3)

                u, v = gap(h), gap(8 * h)
                lo, hi = -100.0, 100.0
                for _ in range(85):
                    mid = (lo + hi) / 2
                    if ratio(mid) < u / v:
                        lo = mid
                    else:
                        hi = mid
                lhat = (response(mid) / u) ** 3
                ahat = mid * lhat ** (1 / 3) * h ** (2 / 3)
                err = max(err, abs(ahat - a), abs(lhat - lam))
                count += 1
    assert err < 1e-8
    print(count, "five-value inversions, largest absolute parameter error", err)


if __name__ == "__main__":
    blind_grid()
    sheared_material()
    invert()
