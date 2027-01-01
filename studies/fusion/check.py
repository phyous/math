"""Exact optical checks in Python 3.10+ standard library.

Optional numerical checks:
OPENBLAS_NUM_THREADS=1 uv run --python 3.12 --with numpy==2.6.0 python check.py --numeric
"""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial, prod, sqrt
import sys


def det3(h):
    a, b, c = h
    return (a[0]*(b[1]*c[2]-b[2]*c[1])
            -a[1]*(b[0]*c[2]-b[2]*c[0])
            +a[2]*(b[0]*c[1]-b[1]*c[0]))


def transpose(h):
    return list(zip(*h))


def multiply(a, b):
    bt = transpose(b)
    return [[sum(x*y for x, y in zip(u, v)) for v in bt] for u in a]


def dot_square(h):
    return sum(x*x for row in h for x in row)


def pair(x, y, z):
    """Permanent and alternating amplitude of three specified rows."""
    a = x[0]*y[1]*z[2]+x[1]*y[2]*z[0]+x[2]*y[0]*z[1]
    b = x[0]*y[2]*z[1]+x[1]*y[0]*z[2]+x[2]*y[1]*z[0]
    return a+b, a-b


def hadamard_test():
    # Omit common 1/(3*8^(3/2)) from both matrices.
    modes = range(8)
    w = [[(-1)**((i & j).bit_count()) for j in modes] for i in modes]
    records = []
    for s in combinations(modes, 3):
        cols = transpose([w[i] for i in s])
        records.append([[[pair(x, y, z) for y in cols] for x in cols] for z in cols])
    count, tight, strict, full = 0, 0, 0, 0
    for z in modes:
        for a in combinations(sorted(set(modes)-{z}), 3):
            for b in combinations(sorted(set(modes)-{z}-set(a)), 3):
                mass = 0
                for record in records:
                    c = [[record[z][i][j][0] for j in b] for i in a]
                    f = [[record[z][i][j][1] for j in b] for i in a]
                    count += 1
                    t = dot_square(f)
                    mass += t
                    if det3(c):
                        full += 1
                    # Sylvester criterion on 6 C C^T - ||F||² I.
                    g = multiply(c, transpose(c))
                    h = [[6*g[i][j] - t*(i == j) for j in range(3)] for i in range(3)]
                    minor = h[0][0]*h[1][1]-h[0][1]**2
                    assert h[0][0] <= 0 or minor <= 0 or det3(h) <= 0
                    if t:
                        if det3(h):
                            strict += 1
                        elif all(h[i][i] >= 0 for i in range(3)) and all(
                                h[i][i]*h[j][j] >= h[i][j]**2
                                for i, j in combinations(range(3), 2)):
                            tight += 1
                assert mass == 9*8**3
    assert full and strict
    print("Hadamard records", count, "full rank", full,
          "certified strict", strict, "positive-mass tight", tight)


def port_tests():
    # Hadamard entries shown without the common 1/2.
    w = [[(-1)**((i & j).bit_count()) for j in range(4)] for i in range(4)]
    # Twice the inverse of J-I.
    k2 = [[1-2*(i == j) for i in range(3)] for j in range(3)]
    accepted = 0
    for ports in product(range(4), repeat=3):
        x, y, z, _ = transpose([w[i] for i in ports])
        m = [[x[i]*y[j]*z[3-i-j] if i != j else 0 for j in range(3)]
             for i in range(3)]
        c = multiply(k2, m)
        gram = multiply(c, transpose(c))
        flat = gram == [[4*(i == j) for i in range(3)] for j in range(3)]
        assert flat == (len({a*b for a, b in zip(x, z)}) == 1)
        accepted += flat
    assert accepted == 16
    for D in range(3, 89):
        k = D//3
        assert Fraction(accepted*k**3*3, 4**3*D**2*k*3*k) == Fraction(k, 4*D**2)

    # A cube root of unity is stored by the exponent mod 3. Direct optical
    # assignments versus row and column phases. Check the ancestor five-cycle.
    records = 0
    for d in range(3, 8):
        for ports in product(range(3), repeat=d):
            for i, j in permutations(range(d), 2):
                optical = ports[j]+2*sum(ports[k] for k in range(d) if k not in (i,j))
                separated = 2*sum(ports)-2*ports[i]-ports[j]
                assert (optical-separated)%3 == 0
            records += 1
        for D in range(d, 43):
            assert Fraction(d*comb(D, d), D**2*comb(D, d-2)) == Fraction(
                (D-d+2)*(D-d+1), D**2*(d-1))
    phase = lambda i, j: int((i-j)%5 not in (1,4))
    for i, j in combinations(range(5), 2):
        diffs = [(phase(i, k)-phase(j, k)) % 3 for k in range(5) if k != i and k != j]
        assert sorted(diffs) == [0, 1, 2]
    print("flat qutrit port choices", accepted, "of 64, Fourier records", records)


def numeric():
    import numpy as np
    rng = np.random.default_rng(261243102)

    def s(a):
        return np.linalg.svd(a, compute_uv=False)[-1]

    def norm2(a):
        return np.vdot(a, a).real

    def polar(a):
        l, _, r = np.linalg.svd(a, full_matrices=False)
        return l @ r

    count = 0
    for D, d in [(4, 3), (5, 4), (8, 5)]:
        # Orthogonalization with a single-mode bunched ancilla.
        r, m = d-2, 2*D+1
        w = np.linalg.qr(rng.normal(size=(m, m))+1j*rng.normal(size=(m, m)))[0]
        x, y, z = w[:, :D], w[:, D:2*D], w[:, -1]
        p = np.linalg.norm(x, axis=1)**2/D
        q = np.linalg.norm(y, axis=1)**2/D
        u = x/np.sqrt(D*p[:, None])
        v = y/np.sqrt(D*q[:, None])
        wt = np.sqrt(p*q)
        error = actual = surrogate = 0.
        for S in combinations(range(m), d):
            ix = np.array(S)
            h = np.zeros((d, d), dtype=complex)
            for i, j in combinations(range(d), 2):
                h[i, j] = h[j, i] = sqrt(factorial(r))*prod(
                    z[S[k]] for k in range(d) if k not in (i, j))
            b = h*np.sqrt(p[ix, None]*q[ix][None, :])
            bs = h*np.sqrt(wt[ix, None]*wt[ix][None, :])
            assert s(b) <= s(bs)+1e-12
            c = u[ix].T @ b @ v[ix]
            cp = polar(u[ix]).T @ b @ polar(v[ix])
            assert norm2(c - x[ix].T @ h @ y[ix]/D) < 1e-22
            assert abs(np.linalg.svd(cp, compute_uv=False)[d-1] - s(b)) < 1e-11
            error += norm2(c-cp)
            actual += d*np.linalg.svd(c, compute_uv=False)[d-1]**2
            surrogate += d*s(b)**2
            count += 1
        assert error <= 2*d*(d-1)**2/D+1e-12
        assert sqrt(actual) <= sqrt(surrogate)+sqrt(d*error)+1e-12
        assert surrogate <= (d-2)/(d-1)+1e-12
        print("D d", D, d, "polar error mass", round(error, 6),
              "actual / surrogate", round(actual, 6), round(surrogate, 6))
    print("numerical optical records", count)


    # Independent draws include repeated labels. Enumerate every tuple.
    count = 0
    for d in (3, 4, 5, 6):
        r = d-2
        p = np.array([.1, .3, .35, .25])
        g = {s: rng.normal()+1j*rng.normal() for s in product(range(4), repeat=r)
             if tuple(sorted(s)) == s}
        eg = sum(abs(g[tuple(sorted(s))])**2*prod(p[i] for i in s)
                 for s in product(range(4), repeat=r))
        eh = 0.
        for z in product(range(4), repeat=d):
            h = np.zeros((d, d), complex)
            for i, j in combinations(range(d), 2):
                h[i, j] = h[j, i] = g[tuple(sorted(
                    z[k] for k in range(d) if k not in (i, j)))]
            eh += prod(p[i] for i in z)*s(h)**2
            count += 1
        assert eh <= r*eg+1e-11
    print("independent-label tuples", count)


if __name__ == "__main__":
    hadamard_test()
    port_tests()
    if "--numeric" in sys.argv:
        numeric()
