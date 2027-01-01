"""Exact permutation and finite-state checks. Python 3 standard library.

Optional larger unitary experiment:
OPENBLAS_NUM_THREADS=1 uv run --python 3.12 --with numpy==2.6.0 python check.py --gates
"""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import permutations
from math import factorial, prod, sqrt
from random import Random


def cycles(s):
    todo = set(range(len(s)))
    c = []
    while todo:
        j = min(todo)
        t = []
        while j in todo:
            todo.remove(j)
            t.append(j)
            j = s[j]
        c.append(tuple(t))
    return c


def mul(s, t):
    return tuple(s[j] for j in t)


def inv(s):
    return tuple(s.index(i) for i in range(len(s)))


@lru_cache(None)
def gram(m):
    """Invert I + G1*x + ... as a group-algebra series to order 4."""
    labels, good = [[] for _ in range(5)], []
    for p in permutations(range(m)):
        c = cycles(p)
        order = m-len(c)
        if order <= 4:
            labels[order].append(p)
        if all(len(t) > 1 for t in c) and m//2-len(c) <= 4:
            good.append((p, c))
    eye = tuple(range(m))
    w = [{eye: 1}]
    for k in range(1, 5):
        a = defaultdict(int)
        for j in range(1, k+1):
            for p in labels[j]:
                for q, b in w[k-j].items():
                    a[mul(p, q)] -= b
        w.append(dict(a))
        assert not any(v for p, v in a.items() if (m-len(cycles(p))-k) % 2)
    assert w[2][eye] == m*(m-1)//2
    return w, good


def phase(word, t):
    """Paulis encoded by X and Z masks with phase i^(x.z)."""
    x, z, h = 0, 0, 0
    for j in t:
        u, v = word[j]
        h += (u & v).bit_count()+2*(z & u).bit_count()
        x ^= u
        z ^= v
    if x or z:
        return None
    return h % 4


@lru_cache(None)
def traces(labels, powers):
    word = [a for a, n in zip(labels, powers) for _ in range(n)]
    out = []
    for s, c in gram(len(word))[1]:
        h = 0
        for t in c:
            v = phase(word, t)
            if v is None:
                break
            h += v
        else:
            out.append((s, len(word)//2-len(c), h % 4))
    return out


def coeffs(a, b, powers):
    """Full contraction through order four, including every inverse term."""
    m = sum(powers)
    w = gram(m)[0]
    x, y = traces(a, powers), traces(b, powers)
    lookup = [dict() for _ in range(5)]
    for t, k, l in y:
        lookup[k][t] = l
    out, conj, split = [0]*5, [0]*5, 0
    for s, r, h in x:
        si = inv(s)
        for k in range(5-r):
            if not lookup[k]:
                continue
            for j in range(5-r-k):
                if len(w[j]) < len(lookup[k]):
                    entries = ((lookup[k].get(mul(s, p)), v) for p, v in w[j].items())
                else:
                    entries = ((l, w[j].get(mul(si, t), 0)) for t, l in lookup[k].items())
                for l, value in entries:
                    if l is None or value == 0:
                        continue
                    z = (h-l) % 4
                    if z & 1:
                        conj[r+k+j] += value if z == 1 else -value
                    else:
                        term = value if z == 0 else -value
                        out[r+k+j] += term
                        if r+k+j == 2 and j == 1:
                            split += term
    norm = prod(prod(range(1, n+1, 2)) for n in powers)
    assert not any(conj)
    assert out[1] == out[3] == 0
    return tuple(Q(out[i], norm) for i in (0, 2, 4)) + (Q(split, norm),)



def permutation_test():
    x, y, z = (1, 0), (1, 1), (0, 1)
    a = (x, y, (2, 0), (2, 1))
    b = (x, (2, 0), (4, 0), (7, 0))
    c = (x, x, z, z)
    d = (x, z, x, z)
    e = (x,)*4
    n, splits, changed = 0, 0, 0
    for u, v in [(a, b), (b, b), (a, a), (b, c), (d, a), (b, e), (c, b)]:
        ref = coeffs(u, v, (1, 1, 1, 1))
        for r in [(1, 1, 1, 1), (3, 1, 1, 1), (1, 3, 1, 1),
                  (5, 1, 1, 1), (3, 1, 3, 1), (3, 3, 1, 1)]:
            const, lead, second, split = coeffs(u, v, r)
            n += 1
            assert const == 0 and lead == ref[1]
            splits += (split != 0)
            changed += (second != ref[2])
            if u in (a, b):
                def state1(ps):
                    exponents = [h for _, k, h in traces(u, ps) if k == 1]
                    assert exponents.count(1) == exponents.count(3)
                    w = exponents.count(0)-exponents.count(2)
                    return Q(w, prod(prod(range(1, i+1, 2)) for i in ps))
                assert state1(r) == state1((1, 1, 1, 1))
    assert splits and changed
    assert coeffs(c, d, (1, 1, 1, 1))[0] == 0
    # The shared-cycle estimate fails for arbitrary repetitions.
    assert coeffs(c, c, (1, 1, 1, 1))[0] != coeffs(c, c, (3, 3, 1, 1))[0]
    print("Gram contractions", n, "nonzero splits", splits,
          "changed next orders", changed)


def tail_test():
    count = 0
    for k in range(1, 35):
        for m in range(1, k+1):
            a = sum(Q((-1)**(k-j), factorial(j)*factorial(k-j))
                    for j in range(m, k+1))/(2*k+1)
            assert abs(a)*prod(range(1, 2*k+2, 2)) <= 4**k
            count += 1
    print("exact tail coefficients", count)


def phase_table(d):
    for x in range(d):
        for z in range(d):
            a = 1j**((x & z).bit_count() % 4)
            yield x, z, [a*(-1)**((j & z).bit_count() % 2) for j in range(d)]


def projector(v):
    return [[a*b.conjugate() for b in v] for a in v]


def unitary_state(d, rng):
    rows = []
    for _ in range(d):
        u = [complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(d)]
        for v in rows:
            c = sum(z*w.conjugate() for z, w in zip(u, v))
            u = [z-c*w for z, w in zip(u, v)]
        r = sqrt(sum(abs(z)**2 for z in u))
        rows.append([z/r for z in u])
    return [v/sqrt(d) for row in rows for v in row]


def matrix_tests():
    rng = Random(8209)
    for d in (2, 4, 8):
        D = d*d
        p = projector(unitary_state(d, rng))
        y = [[0j]*D for _ in range(D)]
        m1 = [[0j]*D for _ in range(D)]
        # A transpose sign cancels between any odd function and its Pauli.
        for x, z, s in phase_table(D):
            a = d * sum(s[j]*p[j][j ^ x] for j in range(D))
            assert abs(a.imag) < 1e-10
            if x//d == z//d == 0 or x%d == z%d == 0:
                assert abs(a) < 1e-10 or x == z == 0
                continue
            for j in range(D):
                f = s[j]/(D*d)
                m1[j ^ x][j] += f*a.real
                y[j ^ x][j] += f*(a.real**3/3-a.real)
        assert max(abs(m1[i][j]-p[i][j]+(i == j)/D)
                   for i in range(D) for j in range(D)) < 1e-12
        fr2 = sum(abs(z)**2 for r in y for z in r)
        red = [[sum(y[k*d+i][j]*y[k*d+l][j].conjugate()
                    for k in range(d) for j in range(D))
                for l in range(d)] for i in range(d)]
        assert abs(sum(red[i][i] for i in range(d))-fr2) < 1e-10
        err = sum(abs(red[i][j]-(i == j)*fr2/d)**2
                  for i in range(d) for j in range(d))
        assert (err < 1e-20) if d == 2 else (0 < err < fr2*fr2)
        assert max(abs(sum(y[k*d+i][k*d+j] for k in range(d)))
                   for i in range(d) for j in range(d)) < 1e-11
        print("d", d, "centered cubic Frobenius squared", round(fr2, 6),
              "scaled marginal fluctuation", round(d**3*err, 6))


def gate_panel():
    """Numerical example only. Use cubic M_3 and scale the exact slack ray."""
    import numpy as np
    rng = np.random.default_rng(240110)
    for d in (4, 8, 16, 32):
        D = d*d
        ix = np.arange(D)
        j = ix[None, :]
        x = ix[:, None]
        dots = np.bitwise_count(np.bitwise_and(x, j))
        phases = (1j)**dots
        parity = (-1.)**dots
        measured = (x//d != 0) | (j//d != 0)
        keep = measured & ((x%d != 0) | (j%d != 0))

        def coeffs(mat):
            a = (mat[j, x ^ j] @ parity)*phases
            assert np.max(abs(a.imag)) < 1e-8
            return a.real

        def build(c):
            out = np.empty((D, D), complex)
            out[x ^ j, j] = ((c*phases) @ parity)/D
            return out

        values = []
        for _ in range(16):
            u, r = np.linalg.qr(rng.normal(size=(d, d))+1j*rng.normal(size=(d, d)))
            u = u*(np.diag(r)/np.abs(np.diag(r)))
            v = u.ravel()/sqrt(d)
            c = np.outer(v, v.conjugate())
            pi = np.eye(D)-c
            a = coeffs(c)
            assert np.max(abs(c-build(a))) < 1e-10
            m3 = build(keep*(d*a)**3/(3*d))
            e = pi @ m3 @ pi
            h = np.linalg.eigvalsh(e)[-1] + 1.e-11
            slack = h*pi-e
            assert np.linalg.eigvalsh(slack)[0] > -1e-9
            assert np.linalg.norm(slack @ v) < 1e-10
            ac, sc = a[measured], coeffs(slack)[measured]
            # Minimize sum |a_i-t*s_i| over t >= 0 by weighted median.
            nz = np.abs(sc) > 1e-14
            w, u = abs(sc[nz]), ac[nz]/sc[nz]
            order = np.argsort(u)
            t = max(0., u[order[np.searchsorted(np.cumsum(w[order]), w.sum()/2)]])
            baseline, fitted = abs(ac).sum()/D, abs(ac-t*sc).sum()/D
            lower = (1-1/D)/np.max(abs(ac))
            assert lower <= fitted+1e-8 and fitted <= baseline+1e-8
            values.append((baseline, fitted, lower))
        print("16 Haar gates, d", d, "mean baseline / feasible / lower",
              np.mean(values, axis=0).round(6).tolist())


if __name__ == "__main__":
    import sys
    permutation_test()
    tail_test()
    matrix_tests()
    if "--gates" in sys.argv:
        gate_panel()
