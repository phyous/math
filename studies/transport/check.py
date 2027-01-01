"""Finite tests of pressure, deformation and scaling. No PDE solver is used."""

from fractions import Fraction as Q
from itertools import product
from math import erfc, sqrt, pi, exp, fsum


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def add(*vectors):
    return tuple(map(sum, zip(*vectors)))


def mul(c, x):
    return tuple(c * a for a in x)


def norm(x):
    return dot(x, x)


def Qproj(k, x):
    return mul(Q(dot(k, x), norm(k)), k) if norm(k) else (0, 0, 0)


def P(k, x):
    return add(x, mul(-1, Qproj(k, x)))


def two_shifts(k, q, s, e, v):
    # Remove scalar Fourier coefficients and the common i factor at each shift.
    def D(k, v):
        return mul(dot(e, k), v)

    def A(k, q, v):
        return P(add(k, q), D(k, v))

    def B(k, q, v):
        return mul(-dot(q, v), Qproj(add(k, q), e))

    x = add(k, q)
    y = add(x, s)
    assert not dot(k, v) and dot(q, e) == dot(s, e) == 0 and norm(e) == 1
    a = A(k, q, v)
    b = B(k, q, v)
    d = D(k, v)
    assert a == add(d, b)
    # (A^2+D^2-2DA) and B^2+BD-DB. After both shifts the
    # coefficient identity holds for each ordered pair of sidebands.
    direct = add(A(x, s, a), D(x, d), mul(-2, D(x, a)))
    rhs = add(B(x, s, b), B(x, s, d), mul(-1, D(x, b)))
    assert direct == rhs
    # In BD the D-shift s is first, whereas it is second in DB.
    comm = add(B(add(k, s), q, D(k, v)), mul(-1, D(x, b)))
    expect = mul(-dot(k, e) * dot(q, v), add(Qproj(y, e), mul(-1, Qproj(x, e))))
    assert comm == expect
    assert norm(comm) <= norm(q) * norm(s) * norm(v)
    if not (norm(x) and norm(y)):
        assert not norm(comm)
        return 1, 0, 0
    # Exact sine^2 of the angle between the projection axes.
    sine2 = 1 - Q(dot(x, y) ** 2, norm(x) * norm(y))
    assert dot(e, k) ** 2 * sine2 <= norm(s)
    return 0, int(bool(norm(comm))), int(bool(norm(direct)))


def tests():
    axes = [
        ((0, 0, 1), (1, 0, 0)),
        ((3, 4, 0), (Q(4, 5), Q(-3, 5), 0)),
        ((2, -1, 2), (Q(2, 3), Q(2, 3), Q(-1, 3))),
    ]
    count = zeros = nc = correction = piola = 0
    for k in product(range(-3, 4), repeat=3):
        v = P(k, (2, 3, 5))
        for q, e in axes:
            for signs in product([-1, 1], repeat=2):
                z, n, c = two_shifts(k, mul(signs[0], q), mul(signs[1], q), e, v)
                count += 1
                zeros += z
                nc += n
                correction += c
        if not norm(k):
            continue
        # Derivative matrix L=I+t e_1 x e_2 of a volume-preserving shear.
        for t in [Q(-3, 4), Q(1, 100), Q(1, 3)]:
            eta = add(k, (0, t * k[0], 0))
            v_back = add(v, (-t * v[1], 0, 0))
            assert not dot(eta, v_back)
            assert 1 - Q(dot(eta, k) ** 2, norm(eta) * norm(k)) <= t * t
            piola += 1
    assert zeros > 0 and nc > count // 3 and correction > count // 3
    print(
        f"{count} ordered shift pairs, {zeros} zero-axis cases, {nc} nonzero commutator actions, {correction} nonzero corrections"
    )
    print(f"{piola} exact volume-preserving shear projection tests")


def exceed(alpha):
    # The shear flow x1 -> x1 - c W(t) sin(2*pi*N*x2) has exact
    # displacement-gradient norm alpha*sup_{[0,1]} |B| at time scale r^2,
    # alpha=2*pi*N*abs(c)*r. Check the reflection and killed-heat formulas.
    a = 2 * fsum((-1) ** j * erfc((2 * j + 1) / (sqrt(2) * alpha)) for j in range(16))
    b = 1 - 4 / pi * fsum(
        (-1) ** j * exp(-pi * pi * (2 * j + 1) ** 2 * alpha**2 / 8) / (2 * j + 1)
        for j in range(48)
    )
    assert abs(a - b) < 2e-15
    assert 0 < a < 1 and a <= 4 * exp(-1 / (2 * alpha**2))
    return a


if __name__ == "__main__":
    tests()
    print("alpha,unit_deformation_exceedance")
    previous = 0.0
    for j in range(5, 31):
        alpha = j / 20
        prob = exceed(alpha)
        assert prob > previous
        print(f"{alpha:.2f},{prob:.12g}")
        previous = prob
