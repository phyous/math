# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.6.0"]
# ///
"""Direct finite tests for opposite tilts and paired support inequality."""

from itertools import product

import numpy as np

rng = np.random.default_rng(3177)
tests = 0
for d in (2, 3, 4, 7):
    for nr in (2, 4, 7, 12):
        for _ in range(36):
            x = rng.normal(size=(nr, d))
            x *= rng.uniform(0.2, 1, size=(nr, 1)) / np.linalg.norm(x, axis=1, keepdims=True)
            mu = rng.lognormal(0, 1, size=nr)
            mu /= sum(mu)
            a = mu @ x
            X = x - a
            S = (X.T * mu) @ X
            R = np.trace(S)
            u = np.linalg.eigh(S)[1][:, -1]
            plus = mu * (1 + X @ u / 2)
            minus = mu * (1 - X @ u / 2)
            dist = ((x[:, None] - x[None]) ** 2).sum(2)
            assert abs(plus @ dist @ minus - 2 * R - 0.5 * np.linalg.norm(S @ u) ** 2) < 1e-12
            r = R**0.5
            e = r**4 / (4096 * d * d)
            g = 128 * e
            assert 2 * r * r + g > (2**0.5 * r + 2 * e) ** 2
            Y = plus @ dist >= 2 * r * r + 2 * g
            assert minus @ Y >= g / 4
            # Exact vertices of K_p via enumerating every sum where all
            # but one mass are either zero or at cap.
            p = rng.uniform(0.02, 0.98)
            if nr > 7:
                continue
            z = []
            for i in range(nr):
                for signs in product([0, 1], repeat=nr - 1):
                    cap = np.insert(np.array(signs, dtype=float), i, 0) * mu
                    cap[i] = p - cap.sum()
                    if 0 <= cap[i] <= mu[i]:
                        z.append(cap @ x / p)
            z = np.array(z)
            D = np.linalg.norm(z[:, None] - z[None, :], axis=-1).max() / 2
            # Any symmetric discrete law in place of uniform W suffices here.
            W = np.linalg.qr(rng.normal(size=(d, d)))[0]
            W = np.r_[W, -W]
            s = rng.uniform(0.01, 0.99)
            bias = mu * np.linalg.norm(X, axis=1)
            bias /= bias.sum()
            xi = X / np.linalg.norm(X, axis=1, keepdims=True)
            V = s * xi[:, None, :] + (1 - s * s) ** 0.5 * W
            val = (V @ z.T).max(axis=2).mean(axis=1)
            assert val @ bias <= D * (1 + s * s) ** 0.5 + 1e-12
            tests += 1
print(tests, "asymmetric trimmed-centroid supports verified")
