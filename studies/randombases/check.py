"""Exact consistency checks for Gaussian conditioning, angular spectra and positive parents."""
from fractions import Fraction as Q
from itertools import product
from math import comb, log, prod


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def invert(a):
    """Gauss-Jordan elimination of a positive definite rational matrix."""
    n = len(a)
    b = [list(row)+[Q(i == j) for j in range(n)] for i, row in enumerate(a)]
    det = 1
    for j in range(n):
        pivot = b[j][j]
        assert pivot > 0
        det *= pivot
        b[j] = [x/pivot for x in b[j]]
        for i in range(n):
            if i != j:
                b[i] = [x-b[i][j]*y for x, y in zip(b[i], b[j])]
    return [r[n:] for r in b], det


def gaussian():
    """Use sum of all m columns (no 1/sqrt(m)) and work in units 1/d."""
    count = 0
    for m, z in product((1, 2, 3, 5, 9, 16), (Q(1), Q(11, 10), Q(3), Q(23, 2))):
        prec = [[Q(i == j)-(1-1/z)/m for i in range(m)] for j in range(m)]
        cov, det = invert(prec)
        assert det*z == 1
        joint = sum(sum(row) for row in cov)
        assert joint == m*z
        for k in range(1, m+1):
            block = [row[:k] for row in cov[:k]]
            inv, det = invert(block)
            a = 1+k*(z-1)/m
            assert det == a
            for i, row in enumerate(inv):
                for j, x in enumerate(row):
                    assert int(i == j)-x == (z-1)/(m*a)
            cross = [sum(row) for row in cov[:k]]
            weights = [dot(row, cross) for row in inv]
            assert all(y == z/a for y in weights)
            variance = joint-dot(weights, cross)
            assert variance/(m*z) == (1-Q(k, m))/a
            if k == 1:
                assert weights[0]**2*det/(m*z) == z/(m+z-1)
            count += 1
    print("Gaussian blocks verified by exact inversion", count)


def angular():
    """Compute monic orthogonal polynomials by Gram-Schmidt under Haar."""
    count = 0
    for d in (2, 3, 4, 11, 37, 101, 257):
        moments = [Q(1, comb(d+r-1, r)) for r in range(21)]
        def inner(f, g):
            return sum(a*b*moments[i+j] for i, a in enumerate(f)
                       for j, b in enumerate(g))
        polynomials = []
        for ell in range(11):
            p = [Q(0)]*ell+[Q(1)]
            for q in polynomials:
                weight = inner(p, q)/inner(q, q)
                for j, x in enumerate(q):
                    p[j] -= weight*x
            assert inner(p, p) > 0
            polynomials.append(p)
            # Conditional moments on the orthogonal complement act on t^r
            # by averaging ((1-t)*Beta(1,d-2))^r. Dimension 2 has Beta=1.
            image = [sum(p[r]*(-1)**i*comb(r, i)/comb(r+d-2, r)
                         for r in range(i, ell+1)) for i in range(ell+1)]
            eigenvalue = Q((-1)**ell, comb(ell+d-2, ell))
            assert image == [x*eigenvalue for x in p]
            averaged_square = (1+(d-1)*eigenvalue)/d
            if ell == 1:
                assert averaged_square == 0
            elif ell > 1:
                assert 0 <= averaged_square <= Q(2, d)
            count += 1
    print("Orthogonal polynomial eigenrelations", count)


# Exact 2 by 2 Hermitian matrices in the Pauli basis (I,X,Y,Z).
I = (Q(1), Q(0), Q(0), Q(0))


def add(*terms):
    return tuple(sum(row) for row in zip(*terms))


def scale(c, v):
    return tuple(c*y for y in v)


def minus(a, b):
    return add(a, scale(-1, b))


def square(a):
    return (dot(a, a),)+scale(2*a[0], a[1:])


def positive(a):
    return a[0] >= 0 and a[0]**2 >= dot(a[1:], a[1:])


def mean(weights, values):
    return add(*(scale(w, x) for w, x in zip(weights, values)))


def commute(a, b):
    return all(a[i]*b[j] == a[j]*b[i] for i in range(1, 4) for j in range(1, i))


def row(j):
    # Three labels. Two are rare. Build the fixed point in reverse so all
    # arithmetic including the noncommuting square root relation is exact.
    n = 500 if j < 6 else 10000
    weights = (Q(1, n+2), Q(1, n+2), Q(n, n+2))
    a = (Q(-1, 5), Q((-1)**j, 10), Q(1, 10), Q(-1, 10))
    if j == 6:
        a = (Q(2), Q(1, 3), Q(1, 2), Q(-1, 3))
    b = (Q(1, 11), Q(2, 9), Q(-1, j+5), Q(1, 7))
    bs = (a, b, scale(Q(-1, n), add(a, b)))
    assert mean(weights, bs) == (0,)*4
    d = mean(weights, map(square, bs))
    zs = [scale(Q(1, 2), minus(minus(square(add(I, x)), I), d)) for x in bs]
    assert mean(weights, zs) == (0,)*4
    assert not commute(zs[0], zs[1])
    for x, z in zip(bs, zs):
        assert positive(add(I, x))
        assert positive(add(I, scale(2, z)))
        assert square(add(I, x)) == add(I, scale(2, z), d)
    v = mean(weights, map(square, zs))
    assert positive(d) and positive(minus(scale(8, v), d))
    return weights, bs, zs, d, v


def repair():
    w, b, z, d, v = zip(*(row(j) for j in range(7)))
    assert positive(minus(I, scale(16, add(*v))))
    assert not positive(minus(I, z[-1][0]))  # large positive spike
    total = (0,)*4
    marginals = [[(0,)*4 for _ in range(3)] for _ in w]
    failed = parents = 0
    reserve = minus(I, add(*d))
    for x in product(range(3), repeat=len(w)):
        mass = prod(weights[i] for weights, i in zip(w, x))
        signed = add(I, *(r[i] for r, i in zip(z, x)))
        if not positive(signed):
            failed += 1
        amplitude = add(I, *(r[i] for r, i in zip(b, x)))
        h = scale(Q(1, 2), add(square(amplitude), reserve))
        assert positive(h)
        effect = scale(mass, h)
        total = add(total, effect)
        for j, i in enumerate(x):
            marginals[j][i] = add(marginals[j][i], effect)
        parents += 1
    assert total == I and failed > 0
    for j in range(len(w)):
        for i in range(3):
            assert marginals[j][i] == scale(w[j][i], add(I, z[j][i]))
    print("Exact positive effects", parents, "marginals", 3*len(w),
          "effects failing positivity without repair", failed)


def constants():
    # Solve (r-1)c = 1+log(rc) on the branch rc>1.
    for r in (1.1, 1.25, 1.5, 2, 3, 5, 10):
        lo = hi = 1/r
        def gap(c):
            return (r-1)*c-1-log(r*c)
        while gap(hi) < 0:
            hi *= 2
        for _ in range(75):
            mid = (lo+hi)/2
            if gap(mid) > 0:
                hi = mid
            else:
                lo = mid
        assert lo > 1/r and abs(gap(lo)) < 1e-12
        print(f"relative visibility {r:g}, random setting constant {lo:.6f}")


if __name__ == "__main__":
    gaussian()
    angular()
    repair()
    constants()
