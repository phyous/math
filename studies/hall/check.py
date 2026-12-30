# /// script
# requires-python = ">=3.12"
# dependencies = ["scipy==1.18.1", "numpy==2.6.0"]
# ///
"""Quantum Hall gap labels, a toroidal covering check and local profiles.

uv run --python 3.12 check.py
"""

from fractions import Fraction as F
from math import gcd, pi, sqrt

import numpy as np
from scipy.spatial import cKDTree


def chern(p, q, mesh):
    """Oriented plaquette sum for the lowest Harper band. No gap labels as input."""
    j = np.arange(q)
    z = 2 * pi * np.arange(mesh) / mesh
    H = np.zeros((mesh, mesh, q, q), dtype=complex)
    H[:, :, j, j] = 2 * np.cos(2 * pi * p * j / q + z[None, :, None])
    H[:, :, j[1:], j[:-1]] = 1
    H[:, :, j[:-1], j[1:]] = 1
    H[:, :, 0, -1] = np.exp(1j * z[:, None])
    H[:, :, -1, 0] = np.exp(-1j * z[:, None])
    e, V = np.linalg.eigh(H)
    v = V[:, :, :, 0]
    links = []
    for axis in [0, 1]:
        a = (np.conj(v) * np.roll(v, -1, axis=axis)).sum(axis=-1)
        assert np.min(abs(a)) > 0.001
        links.append(a / abs(a))
    h, w = links
    B = np.angle(h * np.roll(w, -1, axis=0) * np.conj(np.roll(h, -1, axis=1) * w))
    flux = B.sum() / (2 * pi)
    assert abs(flux - round(flux)) < 1e-8 and np.max(abs(B)) < 3
    return round(flux), np.min(e[:, :, 1] - e[:, :, 0])


def label_check():
    cases = 0
    for q in range(3, 12):
        for p in range(1, q):
            if gcd(p, q) > 1:
                continue
            c, g = chern(p, q, 31)
            c2, g2 = chern(p, q, 55)
            assert c == c2 and min(g, g2) > 0
            assert (p * c - 1) % q == 0 and abs(2 * c) < q, (p, q, c)
            cases += 1
    print("Direct Bloch plaquette comparisons", cases)


def table(limit):
    return np.array(
        [
            (p, pow(p, -1, q), q)
            for q in range(3, limit + 1)
            for p in range(1, q)
            if gcd(p, q) == 1
        ],
        dtype=np.int64,
    )


def verify(table, Q, lower_half, tol=0.002):
    """Return exact bounds on sqrt(Q) times the covering radius.
    Floating-point proposals only pick the site and which boxes to refine.
    Every final upper bound is checked by integer comparisons. At the
    proposed lower-bound center all site distances are retested exactly.
    """
    data = table[(table[:, 2] <= Q) & (table[:, 2] * 2 >= (Q if lower_half else 0))]
    tree = cKDTree(data[:, :2] / data[:, 2, None], boxsize=1)
    points = np.array([[1, 1]], dtype=np.int64)
    # Center coordinates are odd integer pairs divided by 2^(depth+1).
    proposed = 0.0
    best_box = None
    leaves = 0
    for depth in range(30):
        den = 2 ** (depth + 1)
        centers = points / den
        dist, ids = tree.query(centers)
        if dist.max() * sqrt(Q) > proposed:
            proposed = float(dist.max() * sqrt(Q))
            best_box = list(map(int, points[dist.argmax()])) + [den]
        # Single-site box coverage, including wrap across the seams.
        bound = int((proposed + tol * 0.93) * 1000000)
        keep = []
        for (x, y), (a, b, q) in zip(points.tolist(), data[ids].tolist()):
            period = q * den

            def far(delta, period=period, q=q):
                u = delta % period
                return min(u, period - u) + q

            sq = far(q * x - a * den) ** 2 + far(q * y - b * den) ** 2
            if Q * sq * 10**12 > (bound * period) ** 2:
                keep.append((x, y))
            else:
                leaves += 1
        if not keep:
            break
        shifts = np.array([[-1, -1], [-1, 1], [1, -1], [1, 1]])
        points = (2 * np.array(keep)[:, None, :] + shifts).reshape(-1, 2)
    assert not keep and best_box is not None
    x, y, den = best_box
    lower = int((proposed - 1e-6) * 1000000)
    for a, b, q in data.tolist():
        period = q * den
        dx, dy = abs(q * x - a * den), abs(q * y - b * den)
        dist2 = min(dx, period - dx) ** 2 + min(dy, period - dy) ** 2
        assert dist2 * Q * 10**12 >= (lower * period) ** 2
    assert 0 < bound - lower < tol * 1000000
    print(
        "upper half" if lower_half else "all sizes",
        Q,
        len(data),
        "bounds",
        lower / 1e6,
        bound / 1e6,
        "boxes",
        leaves,
    )
    return (lower + bound) / 2e6


def local(table, Q):
    # In the central square for Q/2 <= q <= Q at the origin,
    # the only points are the two unit diagonals for each q.
    a = table[(table[:, 2] <= Q) & (table[:, 2] * 2 >= Q)]
    x, y, q = a.T
    r, s = np.minimum(x, q - x), np.minimum(y, q - y)
    inside = (4 * Q * r * r <= q * q) & (4 * Q * s * s <= q * q)
    assert np.all((r[inside] == 1) & (s[inside] == 1))
    assert np.sum(inside) == 2 * (Q - Q // 2 + 1)
    # A square at an irrational center has the bulk limit.
    xx = (x / q - sqrt(2) + 1.5) % 1 - 0.5
    yy = (y / q - sqrt(3) + 1.5) % 1 - 0.5
    irr = np.sum((abs(xx) * sqrt(Q) < 0.5) & (abs(yy) * sqrt(Q) < 0.5))
    print(
        "unit-square masses",
        Q,
        "origin",
        inside.sum() / Q,
        "irrational",
        irr / Q,
        "bulk",
        9 / (4 * pi**2),
    )


def transformed():
    # Integer change of frames. Compare enumeration of the determinant
    # condition with all original samples in a fixed translated window.
    Q = 128
    samples = table(Q)
    for a, b, c, d in [(0, 1, 0, 1), (1, 2, 0, 1), (1, 3, 1, 2), (2, 5, 1, 3)]:
        tb = pow(a, -1, b) if b > 1 else 0
        td = pow(c, -1, d) if d > 1 else 0
        original = set()
        for p, w, q in samples.tolist():
            if 2 * q < Q:
                continue
            for r in [p, p - q]:
                for s in [w, w - q]:
                    if (
                        Q * (b * r - a * q) ** 2 <= b * b * q * q
                        and Q * (d * s - c * q) ** 2 <= d * d * q * q
                    ):
                        original.add((r, s, q))
        image = set()
        for k in range(-b * d - 1, b * d + 2):
            for i in range(-100, 101):
                for j in range(-100, 101):
                    if k and (i * j - 1) % k:
                        continue
                    if not k and i * j != 1:
                        continue
                    for h in [(i * j - 1) // k] if k else range(-Q, Q + 1):
                        q = b * d * h - d * tb * i - b * td * j + tb * td * k
                        r = d * i - td * k
                        s = b * j - tb * k
                        if (
                            Q <= 2 * q <= 2 * Q
                            and Q * r * r <= b * b * q * q
                            and Q * s * s <= d * d * q * q
                        ):
                            assert (r + a * q) % b == 0 and (s + c * q) % d == 0
                            image.add(((r + a * q) // b, (s + c * q) // d, q))
        assert original == image and original
        print("transformed window", F(a, b), F(c, d), len(image))


if __name__ == "__main__":
    label_check()
    transformed()
    data = table(1024)
    for top in [False, True]:
        for Q in [64, 256, 1024]:
            estimate = verify(data, Q, top)
        u = (2 + sqrt(5)) ** 0.25
        target = 2 / 3**0.75 if top else (u - u**-3) / sqrt(2)
        print("limiting constant", target)
        assert abs(estimate - target) < 0.1
    for Q in [64, 256, 1024]:
        local(data, Q)
