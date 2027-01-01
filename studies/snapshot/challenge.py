"""Exact finite tests of the sky-axis diagnostic.

Use integer matrices up to overall scale. A block has limiting singular
factors .75 and .60, with small noncommuting perturbations of both axes.
Its perturbations tend to zero. The inverse image of the displacement
under a true rotation can be checked on each entire ellipse by a matrix norm.
The example is planar, with no numerical evolution of a spacetime.
"""

from random import Random


def product(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h)


def norm2(x):
    return sum(z * z for z in x)


def adj(x):
    a, b, c, d = x
    return d, -b, -c, a


def det(x):
    a, b, c, d = x
    return a * d - b * c


def chord(x):
    a, b, c, d = x
    return max((a, c), (b, d), key=norm2)


def check_rotation(x, s, t):
    # tan(angle/2)=s/t. The matrix below is (R-I) times s²+t².
    change = (-2 * s * s, -2 * s * t, 2 * s * t, -2 * s * s)
    z = product(adj(x), product(change, x))
    return norm2(z) <= 9 * det(x) ** 2 * (s * s + t * t) ** 2


def run(seed):
    rng = Random(seed)
    # Include a nonsingular, nonconformal final chart.
    stack = [(5, 1, -4, 4)]
    for i in range(1, 91):
        u, v = [rng.randint(-3, 3) for _ in range(2)]
        w = (75 * i, u, v, 60 * i)
        stack.append(product(stack[-1], w))
    f = stack[-1]
    a, b = chord(f)
    count = 0
    for k, y in enumerate(stack[::5]):
        # det/Frobenius² lies between one half and one times t_k/r_k.
        s, t = abs(det(y)), norm2(y)
        c, d = chord(y)
        assert ((a * d - b * c) * t) ** 2 <= 64 * s * s * norm2((a, b)) * norm2((c, d))
        for x in stack[: 5 * k + 1]:
            assert check_rotation(x, s, t)
            count += 1
    # Holding the angle fixed instead carries the long axis far
    # outside the final thin ellipse.
    assert not check_rotation(f, 1, 1000)
    return count


if __name__ == "__main__":
    n = sum(run(i) for i in range(12))
    print(n, "whole-ellipse displacement checks and 228 chord comparisons")
    assert n == 10488
