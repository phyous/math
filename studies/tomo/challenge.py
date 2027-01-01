# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0", "scipy==1.17.0"]
# ///
"""Independent quantitative and finite checks for Pauli tomography.
Run with uv run --python 3.12 challenge.py.
"""

import math
from itertools import product

import numpy as np
from scipy.optimize import brentq, minimize_scalar


def entropy(x):
    if x == 0 or x == 1:
        return 0
    return -x * math.log2(x) - (1 - x) * math.log2(1 - x)


def lsum(q):
    return 2 * 1.5**q + (1 + 1 / math.sqrt(2)) ** q + (1 - 1 / math.sqrt(2)) ** q


def rate(alpha, q):
    return (3 - 2 / q) * alpha + math.log2(lsum(q)) / q


def constants():
    qstar = brentq(lambda t: lsum(t) - 2.0**t, 1, 10)
    slope = 3 - 2 / qstar
    print("Spectrum interpolation", qstar, slope)
    assert abs(qstar - 4.667181689) < 1e-7 and abs(slope - 2.571475864206) < 1e-10
    for x in [0.25, 0.50, 0.75, 0.95]:
        res = minimize_scalar(
            lambda t, x=x: rate(x, t), bounds=(1, qstar), method="bounded"
        )
        print("Optimized rate", x, min(res.fun, rate(x, qstar), rate(x, 1.0)))
    ell, u = 1 / 40, 1 / 43
    h0 = ell * entropy(u / ell) + (1 - ell) * entropy(u / (1 - ell)) - u * math.log2(3)
    gain = (h0 - (math.log2(20 / 3) - 2) * entropy(ell)) / (1 - entropy(ell))
    print("Lower offset", gain)
    assert abs(gain - 0.007770528128216622) < 1e-12
    assert entropy(2 / 9) > 0.75


def kron(seq):
    z = np.eye(1)
    for v in seq:
        z = np.kron(z, v)
    return z


def main():
    paulis = (
        np.array([[0, 1], [1, 0]], complex),
        np.array([[0, -1j], [1j, 0]], complex),
        np.diag([1, -1]),
    )
    basis = [np.linalg.eigh(p)[1] for p in paulis]
    local = np.linalg.eigh(sum(paulis) / np.sqrt(3))[1]
    b = [q.conj().T @ local for q in basis]
    n = 0
    # Harmonic vector from a product of differences on disjoint pairs.
    for L, h in [(4, 1), (5, 2), (6, 2), (7, 3)]:
        C = {L - 1} if L >= 2 * h + 2 else set()
        support = []
        for signs in product(range(2), repeat=h):
            A = {2 * i + s for i, s in enumerate(signs)}
            B = set(range(2 * h)) - A
            src = [int(i in C | A) for i in range(L)]
            dst = [int(i not in C | B) for i in range(L)]
            support.append(((-1) ** sum(signs), src, dst))
        assert all(
            sum(src) == h + len(C) and sum(dst) == L - h - len(C)
            for sign, src, dst in support
        )
        for settings in product(range(3), repeat=L):
            diag = 0.0
            for sign, src, dst in support:
                factors = [
                    b[j][:, v] * b[j][:, w].conj()
                    for j, v, w in zip(settings, src, dst)
                ]
                diag = diag + sign * kron(factors).ravel()
            observed = (diag.conj() @ diag).real / len(support)
            assert math.isclose(observed, 3.0 ** (h - L), rel_tol=1e-10)
            n += 1
    print("Direct coherence diagonals over settings", n)

    rng = np.random.default_rng(5707)
    shadow = []
    for U in basis:
        for v in U.T:
            P = np.outer(v, v.conj())
            shadow.append((P / 3, 3 * P - np.eye(2)))
    count = 0
    for N in (1, 2, 3):
        d = 2**N
        ops = [
            (kron([q[0] for q in sel]), kron([q[1] for q in sel]))
            for sel in product(shadow, repeat=N)
        ]
        for rank in range(1, d + 1):
            W = rng.normal(size=(d, rank)) + 1j * rng.normal(size=(d, rank))
            rho = W @ W.conj().T
            rho /= np.trace(rho)
            probs = [np.trace(p @ rho).real for p, x in ops]
            gamma = sum(
                pr * np.outer(x.ravel(), x.ravel().conj())
                for pr, (p, x) in zip(probs, ops)
            )
            assert abs(np.trace(gamma) - 5**N) < 1e-8
            ev = np.linalg.eigvalsh(gamma)
            assert ev[-1] <= (1 + 1 / math.sqrt(2)) ** N + 1e-10
            for q in (1.0, 1.5, 2.0, 3.0, 4.667181689, 9.5):
                assert sum(np.maximum(0, ev) ** q) <= lsum(q) ** N * (1 + 1e-10)
                count += 1
    print("Entangled-state spectral moment tests", count)
    constants()


if __name__ == "__main__":
    main()
