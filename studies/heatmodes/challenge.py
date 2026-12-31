# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0", "scipy==1.18.1"]
# ///
"""Independent direct divergence optimization, negative control ignoring amplitude constraints."""

import math
import numpy as np
from scipy.optimize import differential_evolution
from scipy.stats import unitary_group


def D(x, y):
    return x * math.log(x / y) + (1 - x) * math.log((1 - x) / (1 - y))


def obj(z, r):
    p, u, *extra = z
    q = p * u
    cost = D(q, p) + r * D(p, q)
    if extra:
        d, t = (q + (p - q) * v for v in extra)
        cost += (1 - r) * (D(p, d) + D(t, q)) + r * D(t, d)
    return (p * (1 - p) + q * (1 - q)) * cost / (2 * (p - q) ** 2)


for r in (0.2, 1 / 3, 0.5, 1 / math.sqrt(2), 0.9):

    def opt(n):
        return differential_evolution(
            lambda z: obj(z, r),
            [(0.0001, 0.5), (0.0001, 0.9999)] + [(0, 1)] * n,
            seed=1532,
            tol=1e-12,
        )

    a, b = opt(0), opt(2)
    print("rho", r, " Cinf", a.fun, " Cone", b.fun, " optimizer", b.x)
    assert min(a.x[0], b.x[0]) > 0.49999
    assert b.fun - a.fun > r * (1 - r) / (4 * (1 + r))
    if r == 0.5:
        assert 0.66048294 < a.fun < 0.66048295 and 0.73794239 < b.fun < 0.73794240
# Control. Relaxing to a classical 5x5 doubly stochastic channel and small leakage.
d = np.array([0.49, 0.38, 0.26, 0.16, 0.08])
perm = np.eye(5)
s = perm[[4, 1, 2, 3, 0]]
c = perm[[4, 0, 1, 2, 3]]


def tests(T):
    p = d[0]
    J = p - T[0, :] @ d
    B = ((p * (1 - p) + d * (1 - d)) * T[0, :])[1:].sum() + (d * d) @ T[0, :] - (d @ T[0, :]) ** 2
    S = sum(T[i, j] * D(d[j], d[i]) for i in range(5) for j in range(5))
    tau = 1 - T[0, 0]
    small = np.minimum(T[4, 1:], T[1, 1:]).sum()
    lhs = min(tau * 0.5, 1 - tau * 0.5)
    rhs = abs(T[4, 0] - 0.5 * tau) + 2 * (tau * (1 - tau) + 4 * small + T[2:4, 0].sum())
    return B * S / (2 * J * J), lhs - rhs


for eps in (0, 0.0001, 0.001, 0.005):
    T = (1 - eps) * (s + c) * 0.5 + eps / 5
    R, defect = tests(T)
    print("leak", eps, " R", R, " quantization violation", defect)
    assert R < 0.73794239 and defect > 0
    assert np.all(T[1:, 0] >= T[0, 1:] / 2)
# Test quantitative distance inequality in genuine unitary block models, with
# no assumption on directional ratio and arbitrary row/column block counts.
rng = np.random.default_rng(2542)
for _ in range(500):
    k = rng.integers(1, 7, size=5)
    blocks = np.r_[0, np.cumsum(k)]
    U = unitary_group.rvs(blocks[-1], random_state=rng)
    T = np.add.reduceat(np.add.reduceat(abs(U) ** 2, blocks[:-1]), blocks[:-1], axis=1)
    R = U[: k[0], : k[0]]
    P = np.eye(k[0]) - R.conj().T @ R
    tau = np.trace(P).real
    r = rng.random()
    rhs = abs(T[4, 0] - r * tau) + 2 * (
        np.trace(P - P @ P).real + 4 * np.minimum(T[4, 1:], T[1, 1:]).sum() + T[2:4, 0].sum()
    )
    assert abs(r * tau - round(r * tau)) <= rhs + 1e-10
print("quantitative row support check passed")
