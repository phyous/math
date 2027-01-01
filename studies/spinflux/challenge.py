# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0"]
# ///
"""Exact tests of the reflection and perturbation identities, ring length 4.

All outputs are derivatives at zero, with a factor of 16 in the reflection
test to clear the normalization. No thermal or spatial seed data are used.
"""

from collections import defaultdict
from functools import cache
from itertools import product

import numpy as np

# Map each of the three input vectors to a signed output or zero.
I = (1, 2, 3)
G = ((0, 3, -2), (-3, 0, 1), (2, -1, 0))
# On-site generator is NEG + I, mixing axes 1 and 2.
NEG = (-2, -1, 0)
RING = tuple((i, (i + 1) % 4) for i in range(4))
WORDS = list(product(range(3), repeat=4))
# u and v have squared norm four. O=u v*/4 is nonproduct and complex.
U = (1, 0, 0, 0, 1j, 1, 0, 0, 1)
V = (-1j, 1, 0, -1, 0, 0, 0, 1, 0)


@cache
def left(a, b):
    return tuple((1 if x > 0 else -1) * a[abs(x) - 1] if x else 0 for x in b)


@cache
def insertion(a, b):
    # tr(4O(a tensor b)) = v* (a tensor b) u. Each complex number
    # here is a Gaussian integer with coordinates bounded by four.
    z = 0j
    for j, x in enumerate(a):
        for k, y in enumerate(b):
            if x and y:
                out = 3 * (abs(x) - 1) + abs(y) - 1
                z += (1 if x * y > 0 else -1) * V[out].conjugate() * U[3 * j + k]
    return int(z.real), int(z.imag)


def histories(degree):
    # One common ordering of all bond and on-site events gives one
    # simplex. Include two shared boundary histories and two independent
    # interior ones. The second arc runs backwards around the ring.
    state = {(I, I, I, I, 0): 1}
    sums = []
    for n in range(degree + 1):
        re = im = perturb = 0
        for (a, b, c, d, mask), w in state.items():
            x, y = insertion(a, b)
            u, v = insertion(d, c)
            re += w * (x * u + y * v)
            im += w * (y * u - x * v)
            if mask == 15:
                for z in (a, b, c, d):
                    w *= sum(int(j == t) - int(j == -t) for t, j in enumerate(z, 1))
                perturb += w
        sums.append((re, im, perturb))
        if n == degree:
            break
        new = defaultdict(int)
        for key, w in state.items():
            for i, j in RING:
                for g in G:
                    r = left(g, key[i])
                    s = left(g, key[j])
                    if any(r) and any(s):
                        t = list(key)
                        t[i], t[j] = r, s
                        new[tuple(t)] += w
                for mode in (NEG, I):
                    r = left(mode, key[i])
                    if any(r):
                        t = list(key)
                        t[i], t[-1] = r, key[4] | (1 << i)
                        new[tuple(t)] += w
        state = new
    return sums


def generator(mask):
    # Independent construction of -H. The spin-one interaction in
    # Cartesian coordinates is swap minus the trace contraction.
    rows = {w: i for i, w in enumerate(WORDS)}
    h = np.zeros((81, 81), dtype=np.int64)
    for col, w in enumerate(WORDS):
        for i, j in RING:
            a = list(w)
            a[i], a[j] = w[j], w[i]
            h[rows[tuple(a)], col] -= 1
            if w[i] == w[j]:
                for c in range(3):
                    a[i] = a[j] = c
                    h[rows[tuple(a)], col] += 1
            if mask >> i & 1:
                h[col, col] += 1
            if mask >> i & 1 and w[i] < 2:
                a = list(w)
                a[i] = 1 - w[i]
                h[rows[tuple(a)], col] -= 1
    assert np.array_equal(h, h.T) and max(np.abs(h).sum(axis=1)) <= 24
    return h


def direct(degree):
    # The norm bound 24**5 and 81 basis vectors leave ample room in int64.
    assert degree <= 5 and 81 * 81 * 24**degree * 16 < 2**63
    ket = np.array(U)
    bra = np.array(V)
    assert sum(abs(ket) ** 2) == sum(abs(bra) ** 2) == 4
    op = np.outer(ket, bra.conj())
    mirror = op.conj().reshape(3, 3, 3, 3).transpose(1, 0, 3, 2).reshape(9, 9)
    obs = np.kron(op, mirror)
    components = [x.astype(np.int64) for x in (obs.real, obs.imag)]
    assert np.array_equal(components[0] + 1j * components[1], obs)
    result = [[0, 0, 0] for _ in range(degree + 1)]
    for mask in range(16):
        h = generator(mask)
        power = np.eye(81, dtype=np.int64)
        for n in range(degree + 1):
            result[n][2] += (-1) ** mask.bit_count() * int(np.trace(power))
            if mask == 15:
                for j, m in enumerate(components):
                    result[n][j] = int((power.T * m).sum())
            if n < degree:
                power = power @ h
    return [tuple(r) for r in result]


if __name__ == "__main__":
    a = histories(5)
    b = direct(5)
    for n, (x, y) in enumerate(zip(a, b, strict=True)):
        print(n, x, y)
        assert x[:2] == y[:2] and x[1] == 0, "reflected arc comparison"
        assert x[2] == y[2], "all-site insertion comparison"
    assert any(x[0] for x in a[1:])
    assert a[4][2] == 24 * 81 and a[5][2] != 0
