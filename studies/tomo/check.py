# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.6.0"]
# ///
"""Independent finite tests for the Pauli setting model."""
import os
for key in ("VECLIB_MAXIMUM_THREADS", "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"
import numpy as np
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt, log2, prod, sqrt



def fixed_power(x, p, bits, scale, upper):
    # All numbers represent units of 1/scale. Directed rounding at every step.
    def rounded(v):
        return (v + (scale-1 if upper else 0)) // scale
    for _ in range(bits):
        r = isqrt(x*scale)
        x = r+int(upper and r*r != x*scale)
    a = scale
    while p:
        if p % 2:
            a = rounded(a*x)
        x = rounded(x*x)
        p //= 2
    return a


def norm_gap(p, bits, upper):
    scale = 1 << 192
    r = isqrt(scale*scale//2)  # floor(scale/sqrt(2))
    q = (r+int(upper), -r-int(not upper))
    bases = (3*scale//4,)*2 + tuple((scale+a+int(upper))//2 for a in q)
    return sum(fixed_power(x, p, bits, scale, upper) for x in bases)-scale


def ln_unit(x):
    assert 1 <= x <= 2
    v = (x-1)/(x+1)
    s = sum(2*v**k/k for k in range(1, 66, 2))
    return s, s+2*v**67/(67*(1-v*v))


LN2 = ln_unit(F(2))


def logarithm(x):
    x = F(x)
    a = 0
    while x >= 2:
        x /= 2
        a += 1
    while x < 1:
        x *= 2
        a -= 1
    l, u = ln_unit(x)
    return a+l/LN2[1], a+u/LN2[0]


def entropy(p):
    return tuple(-p*a-(1-p)*b for a, b in zip(logarithm(p)[::-1], logarithm(1-p)[::-1]))


def rates():
    n = 36
    l, u = 4 << n, 5 << n
    while l+1 < u:
        p = (l+u)//2
        if norm_gap(p, n, False) > 0:
            l = p
        else:
            assert norm_gap(p, n, True) < 0
            u = p
    assert norm_gap(l, n, False) > 0 and norm_gap(u, n, True) < 0
    qlo, qhi = F(l, 1 << n), F(u, 1 << n)
    slope = 3-2/qhi
    assert slope < F("2.571476")
    assert 1+slope/2 < F("2.285738")
    assert 1+(slope-2)*F(3, 4) < F("1.429")
    assert entropy(F(2, 9))[0] > F(3, 4)
    assert F(7, 9)*logarithm(3)[0]+F(2, 9) > F("1.45")
    assert entropy(F(1, 8))[0] > F(1, 2)
    assert F(7, 8)*logarithm(3)[0]+F(1, 8) > F("1.5")
    ma = logarithm(F(97*7, 4))[0]/5
    assert F("1.48145") < ma < F("1.481454")
    t, v = F(1, 40), F(1, 43)
    lo, hi = entropy(t)
    term = logarithm(F(20, 3))
    gains = []
    for i in (0, 1):
        f = t*entropy(v/t)[i]+(1-t)*entropy(v/(1-t))[i]-v*logarithm(3)[1-i]
        num = f-(term[1-i]-2)*(hi if i == 0 else lo)
        gains.append(num/(1-(lo if i == 0 else hi)))
    assert F(".00777052812") < gains[0] <= gains[1] < F(".00777052814")
    assert logarithm(F(3, 2))[0]+F(3, 4)*term[0] > F(5, 2)
    print("Certified root bracket", float(qlo), float(qhi), "gain", float(gains[0]))
    for alpha in (.25, .5, .75, .9):
        old = max(1+2*alpha, log2(1.5)+alpha*log2(20/3))
        new = max(old, log2(1.5)+alpha*log2(20/3)+float(gains[0])*(1-alpha))
        # Approximate comparison curves. In this range
        # the minimizing Zhang-Cui parameter has binary entropy alpha.
        left, right = 0, .4
        for _ in range(60):
            v = (left+right)/2
            if -v*log2(v)-(1-v)*log2(1-v) > alpha:
                right = v
            else:
                left = v
        u1 = 2*alpha+log2(3)-v*log2(1.5)
        u2 = 2*alpha+max(log2(97*7/4)/5, alpha+log2(7/4))
        up = min(u1, u2)
        tightened = min(up, 1+float(slope)*alpha)
        assert new > old or tightened < up
        print(f"alpha {alpha:.2f}, lower {old:.6f} to {new:.6f}, upper {up:.6f} to {tightened:.6f}")


def matchings(labels):
    # Noncrossing perfect matchings give signed transversals of the slice.
    if not labels:
        yield ()
        return
    for i in range(1, len(labels), 2):
        for left in matchings(labels[1:i]):
            for right in matchings(labels[i+1:]):
                yield ((labels[0], labels[i]),)+left+right


def inverse(g):
    a = [[F(x) for x in row]+[F(i == j) for j in range(len(g))] for i, row in enumerate(g)]
    for j in range(len(g)):
        assert a[j][j] > 0
        a[j] = [x/a[j][j] for x in a[j]]
        for i in range(len(g)):
            if i != j and a[i][j]:
                a[i] = [x-a[i][j]*y for x, y in zip(a[i], a[j])]
    return [row[len(g):] for row in a]


def incidence():
    dims = []
    for h in range(1, 6):
        labels = tuple(range(2*h))
        sets = list(map(frozenset, combinations(labels, h)))
        vectors = []
        for pairs in matchings(labels):
            # A sparse row records only nonzero signed transversals.
            row = {a: prod((i in a)-(j in a) for i, j in pairs) for a in sets}
            nz = {a: x for a, x in row.items() if x}
            assert len(nz) == 2**h
            for t in combinations(labels, h-1):
                assert sum(v for a, v in nz.items() if a.issuperset(t)) == 0
            for a in sets:
                assert sum(v*4**len(a & b) for b, v in nz.items()) == 3**h*row[a]
            vectors.append(nz)
        # No numerical rank tolerance. The inverse checks independence
        # and gives the diagonal of the orthogonal projection.
        gram = [[sum(v*g.get(a, 0) for a, v in f.items()) for f in vectors] for g in vectors]
        inv = inverse(gram)
        assert len(vectors)*(h+1) == len(sets)
        for a in sets:
            present = [(j, f[a]) for j, f in enumerate(vectors) if a in f]
            diag = sum(inv[i][j]*u*v for i, u in present for j, v in present)
            assert diag == F(1, h+1)
            assert 4**h > 3**h
        dims.append(len(vectors))
    print("Exact harmonic basis dimensions", dims)
    tests = 0
    for m in range(1, 6):
        strings = [(s, 9**sum(x != 0 for x in s)) for s in product(range(4), repeat=m)]
        for setting in product((1, 2, 3), repeat=m):
            total = sum(a for s, a in strings
                        if all(x == 0 or x == y for x, y in zip(s, setting)))
            assert total == 10**m
            tests += 1
    print("Weighted flip identities", tests)


def experiment(n):
    """Enumerate the actual Pauli-basis probabilities and observed shadows."""
    axes = (np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]),
            np.diag([1, -1]))
    effects = [(np.eye(2)+s*a)/2 for a in axes for s in (-1, 1)]
    ps, shadows = [np.ones((1, 1))], [np.ones((1, 1))]
    for _ in range(n):
        ps = [np.kron(p, q) for p in ps for q in effects]
        shadows = [np.kron(p, 3*q-np.eye(2)) for p in shadows for q in effects]
    return np.array(ps)/3**n, np.array(shadows)


def nuclear(a):
    return np.abs(np.linalg.eigvalsh(a)).sum()


def protocol():
    rng = np.random.default_rng(545208)
    data = {n: experiment(n) for n in range(1, 5)}
    blocks = dropped = checked = wrong = 0
    for n in range(1, 5):
        d = 2**n
        for rank in sorted({1, 2, min(d, 3), d}):
            for case in ("generic", "empty", "sparse", "generic2"):
                w = rng.normal(size=(d, rank))+1j*rng.normal(size=(d, rank))
                if case == "empty":
                    w[d//2:] = 0
                rho = w@w.conj().T
                rho /= rho.trace()
                sample = 3 if case == "sparse" else 769
                stored = []
                # First generate all measurement records, with no learned inputs.
                for k in range(n):
                    q = 2**(n-k)
                    observed, shadows = data[n-k]
                    pa = []
                    for x in range(2**k):
                        u = slice(q*x, q*x+q)
                        a = rho[u, u]
                        prob = np.einsum("kij,ji->k", observed, a)
                        assert max(abs(prob.imag)) < 1e-12 and min(prob.real) >= -1e-12
                        pa.append(np.maximum(prob.real, 0))
                    prob = np.array(pa)
                    assert abs(prob.sum()-1) < 1e-11
                    draw = rng.multinomial(sample, prob.ravel()).reshape(prob.shape)
                    stored.append((prob, draw))

                nodes = [np.eye(1)]*d
                cumulative_loss = 0
                for k in reversed(range(n)):
                    q = 2**(n-k)
                    _, shadows = data[n-k]
                    prob, draw = stored[k]
                    nxt = []
                    for x in range(2**k):
                        blocks += 1
                        p = np.zeros((q, q), dtype=complex)
                        p[:q//2, :q//2] = nodes[2*x]
                        p[q//2:, q//2:] = nodes[2*x+1]
                        u = slice(q*x, q*x+q)
                        a = rho[u, u]
                        assert np.linalg.norm(p@p-p) < 1e-10
                        choices = p@shadows@p
                        mean = np.einsum("k,kij->ij", prob[x], choices)
                        assert np.linalg.norm(mean-p@a@p) < 1e-10
                        if 1e-10 < prob[x].sum() < 1-1e-10 and np.linalg.norm(mean) > 1e-8:
                            assert np.linalg.norm(mean/prob[x].sum()-p@a@p) > 1e-13
                            wrong += 1
                        moment = prob[x]@np.sum(abs(choices)**2, axis=(1, 2))
                        for power in (1, 2, 4.6671816893, 10):
                            nu = (2*1.5**power + (1+sqrt(.5))**power
                                  + (1-sqrt(.5))**power)**(1/power)
                            bound = prob[x].sum()*(round(p.trace().real)**(2-2/power))*nu**(n-k)
                            assert moment <= bound + 1e-9
                        y = np.einsum("k,kij->ij", draw[x]/sample, choices)
                        if k > 0:
                            vals, vecs = np.linalg.eigh(y)
                            basis = vecs[:, np.flatnonzero(vals > 1e-10)[-rank:]]
                            keep = basis@basis.conj().T
                            assert np.linalg.norm(p@keep-keep) < 1e-8
                            loss = np.trace((p-keep)@a).real
                            assert -1e-9 <= loss <= 2*nuclear(y-mean)+1e-9
                            cumulative_loss += loss
                            dropped += int(draw[x].sum() == 0)
                            nxt.append(keep)
                        else:
                            tail = 1-mean.trace().real
                            assert abs(cumulative_loss-tail) < 1e-8
                            assert nuclear(rho-mean) <= 2*sqrt(max(tail, 0))+1e-8
                            checked += 1
                    nodes = nxt
    assert dropped and wrong
    print("Prefix trees", checked, "blocks", blocks, "unobserved prefixes", dropped,
          "conditional-normalization failures", wrong)


if __name__ == "__main__":
    rates()
    incidence()
    protocol()
