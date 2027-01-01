"""Two independent diagnostics for the directional test. Standard library only."""

from fractions import Fraction as F
from math import isqrt


def shells():
    for a in (F(j, 100) for j in range(1, 100)):
        # Unit ball minus its central ball of radius a. H in units of pi,
        # computed by integrating the two line sections in the article's H.
        i1 = (1 - a * a) * F(2, 3) * a**3 + F(2, 5) * a**5
        i3 = F(2, 5) * a**5
        overlap = F(8, 15) - 2 * i1 + F(2, 3) * i3
        # Newtonian self energy in units of pi squared. The cross term
        # integrates the potential of the outer ball over the inner ball.
        energy = F(32, 15) * (1 + a**5) - 16 * (a**3 / 3 - a**5 / 15)
        assert energy == 4 * overlap
        inertia = F(4, 15) * (1 - a**5)
        deficit = 1 - overlap / (2 * inertia)
        assert deficit == F(5, 2) * (a**3 - a**5) / (1 - a**5)
        r6 = (1 - a**3) ** 5 / (1 - a**5) ** 3
        assert 0 < deficit <= 1 - r6 and (1 - deficit) ** 3 <= r6
    print("99 concentric shells, exact chord and energy identities")


def sq(a, b):
    return (0 if a <= 0 <= b else min(a * a, b * b), max(a * a, b * b))


def ceil(n, d):
    return -((-n) // d)


def tilted(n=512):
    # Test +H_c at c=.91 and -H_c at c=-1.36.
    # lambda is negative in each case. Store c and -lambda in thousandths.
    trials = [(1, 910, 123), (-1, -1360, 268)]
    totals = [0, 0]
    scale = 10**9
    for pole in range(3):
        # The omitted faces have the same integral by central symmetry.
        for i in range(-n, n, 2):
            for j in range(-n, n, 2):
                box = [(i, i + 2), (j, j + 2)]
                box.insert(pole, (n, n))
                # Unscaled cube coordinates divided by n parametrize a face.
                length_lo = low = high = smin = smax = 0
                for (a, b), f in zip(box, [4, 2, 1], strict=True):
                    x, y = sq(a, b)
                    length_lo += x
                    low += x * f * f
                    high += y * f * f
                    smin += a * f
                    smax += b * f
                u, v = sq(smin, smax)
                # Numerators are scaled by n^2, roots by scale.
                rootlo = isqrt(low * scale**2)
                roothi = isqrt(high * scale**2) + 1
                root0 = isqrt(length_lo * scale**2)
                for k, (sign, c, ell) in enumerate(trials):
                    num = (
                        (1000 - c) * high - 1000 * u
                        if sign == 1
                        else 1000 * v - (1000 - c) * low
                    )
                    den = low * low * rootlo if num >= 0 else high * high * roothi
                    # Pointwise upper bounds on 1000 times (signed H - lambda)
                    # times the radial area factor, rounded up after scaling.
                    value = ceil(8 * num * n**3 * scale**2, den)
                    value += ceil(ell * n**3 * scale**2, length_lo * root0)
                    totals[k] += max(0, value)
    for total, (_, c, ell) in zip(totals, trials, strict=True):
        # Each cell has parameter area 4/n^2. Multiply by cap 3 and
        # divide by 2 pi for the three positive faces. Use pi > 3.14.
        bound = -F(ell, 1000) + F(12 * total * 100, 628 * n * n * scale * 1000)
        print("load", F(c, 1000), "upper bound", bound, float(bound))
        assert bound < 0


if __name__ == "__main__":
    shells()
    tilted()
