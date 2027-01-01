"""Finite stress tests. These are not a proof of the thermodynamic limit."""

from cmath import exp
from itertools import product
from math import cos, isclose, pi


def cuts():
    cases = 0
    for n in range(5, 16):
        for width in range(1, (n - 1) // 2 + 1):
            for bits in range(1, 1 << n):
                left = (bits & -bits).bit_length() - 1
                right = bits.bit_length() - 1
                if left < width or right >= n - width:
                    continue
                choices = range(left, left + width)
                assert len(choices) == width and choices[-1] < n - 1, "cut window"
                seen = 0
                for a in choices:
                    first = bits & ((1 << (a + 1)) - 1)
                    second = bits ^ first
                    assert first > 0
                    if right - left >= width:
                        assert second > 0, "both excited"
                    lower = max(0, a - 1)
                    upper = min(n, a + 3)
                    mask = ((1 << upper) - 1) ^ ((1 << lower) - 1)
                    seen += bool(bits & mask)
                assert seen <= 4 * bits.bit_count(), "boundary count"
                cases += 1
    for r in range(1, 30):
        for i, j in product(range(55), repeat=2):
            x, y = set(range(i, i + r)), set(range(j, j + r))
            assert len(x ^ y) == 2 * min(r, abs(i - j)), "column commutator"
    return cases


def crossings():
    # Two colors of a particle hop with opposite signs. At fixed momentum
    # the two energy bands cross at pi/2. Test both independent and
    # linearly dependent probes, in complex coordinates at all momenta.
    total = 0
    for n in range(5, 46):
        for k in range(n):
            angle = 2 * pi * k / n
            v = [exp(-1j * angle * x) / n for x in range(n)]
            for i in range(n):
                assert abs(v[i - 1] - exp(1j * angle) * v[i]) < 1e-12
            assert isclose(n * sum(abs(x) ** 2 for x in v), 1, abs_tol=1e-12), (
                "momentum normalization"
            )

            def measured(sign, n=n, v=v):
                return n * sum(
                    v[i].conjugate()
                    * (4 * v[i] + sign * (v[i - 1] + v[(i + 1) % n]) / 2)
                    for i in range(n)
                )

            a, b = measured(1), measured(-1)
            assert (
                abs(a - (4 + cos(angle))) < 1e-12 and abs(b - (4 - cos(angle))) < 1e-12
            ), "two branches"
            # Gram and energy matrices from probes (1,1), (1,i).
            for z in (1j, 1):
                g = [[2, 1 + z], [1 + z.conjugate(), 2]]
                t = [[a + b, a + z * b], [a + z.conjugate() * b, a + b]]

                def shifted(u, g=g, t=t):
                    return (t[0][0] - u * g[0][0]) * (t[1][1] - u * g[1][1]) - (
                        t[0][1] - u * g[0][1]
                    ) * (t[1][0] - u * g[1][0])

                for u in (0, 4, 4.5, a, b):
                    assert (
                        abs(shifted(u) - abs(z - 1) ** 2 * (a - u) * (b - u)) < 1e-11
                    ), "probe determinant"
            total += 1
    return total


def reflection():
    # The reflected coefficient is evaluated at -p. The exact DFT here
    # uses both orders of a cyclic correlation of a complex-valued probe.
    count = 0
    for n in range(3, 25):
        x = [complex(j % 3 - 1, j % 4) for j in range(n)]
        y = [complex((j * j) % 5, (-j) % 3) for j in range(n)]

        def fourier(v, k, n=n):
            return sum(v[j] * exp(2j * pi * k * j / n) for j in range(n))

        corr = [
            sum(x[j].conjugate() * y[(j - h) % n] for j in range(n)) for h in range(n)
        ]
        for k in range(n):
            res = fourier(corr, k)
            target = fourier(x, -k).conjugate() * fourier(y, -k)
            assert abs(res - target) < 1e-8, "reflection"
            count += 1
    return count


def sampling():
    for n in range(4, 200):
        gap = min(4 + cos(2 * pi * k / n) for k in range(n))
        if n % 2 == 0:
            assert abs(gap - 3) < 1e-13
        else:
            assert abs(gap - (4 - cos(pi / n))) < 1e-13, "odd ring"
            delta = pi / n
            assert abs(gap - 3 - 0.5 * delta**2) < delta**4 / 24
    return 196


if __name__ == "__main__":
    print("patterns and widths", cuts())
    print("two-band momenta", crossings())
    print("reflected coefficients", reflection())
    print("rings at sampling edge", sampling())
