# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.6.0"]
# ///
"""Finite checks for the normalized sensor analysis. No external data."""
import os
for key in ("VECLIB_MAXIMUM_THREADS", "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"

from fractions import Fraction as F
from math import ceil, log, sqrt
import numpy as np


def exact():
    # Finite rectangular exposure arrays. Verify every shift and cutoff, including
    # truncated modal tails which need not sum to the full infinite exposure.
    weights = (F(2, 13), F(3, 13), F(2, 13), F(4, 13), F(2, 13))
    defects = tuple(F(1, k) for k in (2, 3, 5, 8, 13))
    moments, rows = [], []
    for n in range(41):
        f = [w*(1-s)**n for w, s in zip(weights, defects)]
        m = sum(f)
        moments.append(m)
        rows.append([v/m for v in f])
    totals = [sum(col) for col in zip(*rows)]
    assert sum(totals) == 41
    counts = 0
    for n in range(1, 41):
        assert 1-moments[n]/moments[n-1] == sum(
            p*s for p, s in zip(rows[n-1], defects))
        for j in range(1, 6):
            assert sum(rows[n][:j]) <= sum(rows[n-1][:j])
            counts += 1
        lhs = sum(1-moments[l+1]/moments[l] for l in range(n))
        fast = [j for j, s in enumerate(defects) if 1/s <= n]
        slow = [j for j, s in enumerate(defects) if 1/s > n]
        spent = sum(defects[j]*totals[j] for j in fast)
        tail = sum(defects[j]*row[j] for j in fast for row in rows[n:])
        early = sum(defects[j]*row[j] for j in slow for row in rows[:n])
        assert early <= 1 and lhs == spent-tail+early
    print("exact cutoffs 40, monotone prefixes", counts)


def reverse_digits(k):
    x = 0.
    for digit in bin(k)[2:]:
        x = (x+int(digit))*.5
    return x


def geometry():
    # Aligned blocks for the second phase rule, in exact binary arithmetic.
    for level in range(1, 10):
        length = 2**level
        for offset in range(14):
            first = offset*length
            points = sorted(reverse_digits(j) for j in range(first, first+length))
            assert all(p == points[0]+j/length for j, p in enumerate(points))
    # Compare (23) with direct summation on variable radii and a nonconstant
    # exposure target. Test both lateral jitter directions at all scales.
    j = np.arange(1, 8193)
    s = 1./(j+1)
    q = (1.+((17*j) % 19)/19)
    rng = np.random.default_rng(9103)
    worst, count = 0., 0
    for eta in (j*(sqrt(5)-1)/2, np.array([reverse_digits(i) for i in j])):
        for offsets in (0., 0.01*s, rng.uniform(-.01, .01, size=len(j))*s):
            nodes = np.sqrt(1-s)*np.exp(2j*np.pi*(eta+offsets))
            for k in range(0, 13, 2):
                t = 2**k
                for theta in (.0, .28125, .734375):
                    z = sqrt(1-1/t)*np.exp(2j*np.pi*theta)
                    charge = np.cumsum(s*q)
                    for budget in (0.05, 1., 2., 3.):
                        chosen = charge <= budget + (charge[t-2] if t >= 2 else 0)
                        vals = abs(nodes[chosen]-z)/abs(1-nodes[chosen]*z.conjugate())
                        exact_density = np.sum(1-vals)
                        reference = .5*np.sum(s[chosen & (j+1 > t)])
                        diff = abs(exact_density-reference)
                        worst = max(worst, diff)
                        count += 1
    assert count == 504 and worst < 8
    print("126 exact translated grids, 504 finite density tests, max additive error",worst)


def balance(count, exposure):
    # Strictly positive matrix scaling on a finite prefix.
    j = np.arange(1, count+1)
    s = 1./(1+j)
    rows = ceil(sum(exposure))
    t = np.arange(rows)
    powers = np.exp(np.log1p(-s)[None, :]*t[:, None])
    target = exposure*rows/sum(exposure)
    w = np.exp(-np.cumsum(s*target))*s
    for _ in range(10000):
        p = powers*w
        p /= p.sum(axis=1)[:, None]
        e = p.sum(axis=0)
        if np.max(abs(e/target-1)) < 1e-13:
            break
        w *= target/e
    else:
        raise AssertionError("finite scaling did not converge")
    assert np.max(abs(p.sum(axis=1)-1)) < 1e-13
    assert np.max(abs(p.sum(axis=0)-target)) < 2e-12
    return np.sqrt(p), w


def experiment(count, Q):
    j = np.arange(1, count+1)
    a, w = balance(count, np.full(count, Q, dtype=float))
    t = np.arange(len(a))
    def bounds(theta, replay=False):
        mat = a*np.exp((2j*np.pi*t[:, None])*theta[None, :])
        values = np.linalg.eigvalsh(mat.T.conj()@mat)/Q
        if replay:
            # Build each row by repeated evolution of the previous unit row.
            lam = np.sqrt(j/(j+1))*np.exp(2j*np.pi*theta)
            state = np.sqrt(w)
            check = []
            for _ in t:
                state = state/np.linalg.norm(state)
                check.append(state)
                state = state*lam
            sigma = np.linalg.svd(check, compute_uv=False)
            assert np.max(abs(sigma[::-1]**2/Q-values)) < 1e-10
        return values[0], values[-1]
    ordered = bounds(j/count, True)
    bit = bounds(np.array([reverse_digits(i) for i in j]), True)
    gold = bounds((j*(sqrt(5)-1)/2) % 1, True)
    rng = np.random.default_rng(20270101+count*100+Q)
    rand = [bounds(rng.random(count))[0] for _ in range(100)]
    perm = [bounds(rng.permutation(j)/count)[0] for _ in range(100)]
    print(f"{count:3d} {Q}  {ordered[0]:.6f}  {np.median(rand):.6f}  {max(rand):.6f}  "
          f"{np.median(perm):.6f}  {max(perm):.6f}  {bit[0]:.6f}  {gold[0]:.6f}")
    assert min(bit[0], gold[0]) > .45
    assert max(bit[1], gold[1]) < 1.5
    if Q == 4 and count == 128:
        assert .85932 < gold[0] < .85934 and .82554 < bit[0] < .82556
        assert .00052 < ordered[0] < .00054


if __name__ == "__main__":
    exact()
    geometry()
    balance(71, 1.+(np.arange(71)*17 % 13)/5)
    print(" N  Q  ordered   iid med   iid best  perm med  perm best binary    golden")
    for count in (32, 64, 128):
        for Q in (2, 4, 8):
            experiment(count, Q)
