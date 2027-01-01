"""Test the cyclic reconstruction with exactly represented complex transfers."""

from fractions import Fraction as Q
from random import Random


# Gaussian integers as pairs. Matrix entries in row-major order.
def mul(z, w):
    a, b = z
    c, d = w
    return (a * c - b * d, a * d + b * c)


def add(z, w):
    return (z[0] + w[0], z[1] + w[1])


def conj(z):
    return (z[0], -z[1])


def star(a):
    return tuple(conj(a[i]) for i in (0, 2, 1, 3))


def dot(a, b):
    return tuple(
        add(mul(a[i], b[j]), mul(a[i + 1], b[j + 2])) for i in (0, 2) for j in (0, 1)
    )


def run(word):
    a = word[0]
    for b in word[1:]:
        a = dot(a, b)
    return a


def trace(a):
    return add(a[0], a[3])


def square(z):
    return z[0] ** 2 + z[1] ** 2


def hs(a):
    return sum(map(square, a))


def reflected(word):
    z = trace(run(word + [star(a) for a in word[::-1]]))
    assert z[1] == 0 and z[0] > 0, "reflected positivity"
    return z[0]


def frame(g):
    z = (g.randrange(8, 15), g.randrange(-9, 10))
    r, s = g.randrange(-1, 2), g.randrange(-1, 2)
    # A scalar times a unitary matrix.
    return (z, (-r, s), (r, s), conj(z))


def main():
    if not __debug__:
        raise RuntimeError("Use assertions.")
    g = Random(9031708)
    M = 10**11
    s = 10 * Q(1, 10**12) * Q(9, 8) ** 8
    d = Q(8, 9)
    D = Q(99, 100) * d * d
    assert Q(1, M) < s, "singular tail"
    imag = 0
    count = 0
    for k in range(2, 19):
        for _ in range(32):
            frames = [(frame(g), frame(g)) for i in range(k)]
            a = [
                dot(dot(u, ((M, 0), (0, 0), (0, 0), (1, 0))), star(v))
                for u, v in frames
            ]
            for i, (_, v) in enumerate(frames):
                u = frames[(i + 1) % k][0]
                assert 4 * square(dot(star(v), u)[0]) >= D**2 * hs(v) * hs(u), (
                    "leading alignment"
                )
            z = trace(run(a))
            imag += int(z[1] != 0)
            via_trace = Q(1)
            via_norm = Q(1)
            for i, m in enumerate(a):
                n = a[(i + 1) % k]
                via_trace *= Q(reflected([m, n]), reflected([m]))
                via_norm *= Q(hs(dot(m, n)), hs(m))
            assert via_norm == via_trace, "cyclic reflection identity"
            # Use magnitude, even when phase is nonzero.
            ratio = Q(square(z), 1) / via_trace
            err = 6 * k * s / d**4
            assert ratio < 1 + err and 1 < ratio * (1 + err), "cyclic trace estimate"
            count += 1
    assert imag > 500, "phase coverage"
    print(count, "products,", imag, "nonreal traces")


if __name__ == "__main__":
    main()
