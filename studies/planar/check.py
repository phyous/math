# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0", "scipy==1.18.1"]
# ///
"""Direct magnetic Rayleigh-Ritz test on three-dimensional axisymmetric cavities."""

from math import pi, sqrt
from functools import lru_cache
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import brentq
from scipy.special import jn_zeros, ellipe, roots_legendre, eval_legendre

BASE = float(jn_zeros(0, 1)[0] ** 2)


def body(T, w):
    """Width ratio w of a semi-elliptic rim. w=0 gives a straight wall."""
    a = T / 2
    R = 1 - w * a
    vol = pi * T * R**2 + 2 * pi * T * w * a * (pi * R / 4 + w * a / 3)
    # Integral of sin(theta) times the speed around a quarter ellipse.
    if w == 1:
        z = 1
    elif w == 0:
        z = pi / 4
    elif w > 1:
        b = sqrt(w * w - 1)
        z = (w + np.arcsinh(b) / b) / 2
    else:
        b = sqrt(1 - w * w)
        z = (w + np.arcsin(b) / b) / 2
    surface = 2 * pi * R**2 + 4 * pi * a * (R * ellipe(1 - w * w) + w * a * z)
    return vol * (2 * pi / surface) ** 1.5, surface, vol


@lru_cache(None)
def rule(n):
    return roots_legendre(n)


def mesh(n, T, w):
    """Tensor Gauss in the core and polar Gauss on the half ellipse.

    Coordinates r,zeta=2z/T. Weights are dr dzeta/2.
    """
    a = T / 2
    R = 1 - a * w
    x, q = rule(n)
    s, t = np.meshgrid(x, x, indexing="ij")
    s = s.ravel()
    t = t.ravel()
    weights = np.outer(q, q).ravel()
    points = []
    # For an optional rapidly decaying basis function use smaller panels near R.
    cuts = sorted(set([0.0, R, max(0.0, R - 5 * a), max(0.0, R - 36 * a)]))
    for left, right in zip(cuts, cuts[1:]):
        points.append(
            (left + (right - left) * (s + 1) / 2, t, weights * ((right - left) / 4))
        )
    if w:
        rho = (s + 1) / 2
        theta = t * pi / 2
        points.append(
            (
                R + w * a * rho * np.cos(theta),
                rho * np.sin(theta),
                weights * (w * a * pi / 8) * rho,
            )
        )
    return tuple(np.concatenate(v) for v in zip(*points))


def poly(m, x):
    p = eval_legendre(m, x)
    if not m:
        return p, np.zeros_like(x)
    # The derivative via lower Legendre modes avoids subtraction near x=±1.
    dp = sum((2 * k + 1) * eval_legendre(k, x) for k in range(m - 1, -1, -2))
    return p, dp


def ritz(T, w, n, radial=6, rim=4, vertical=2):
    a = T / 2
    R = 1 - w * a
    r, zeta, q = mesh(n, T, w)
    _, _, volume = body(T, w)
    assert abs(2 * pi * T * (q @ r) / volume - 1) < 2e-12
    # B = r p(r,zeta) e_theta, divergence-free and tangent everywhere.
    # curl B has orthogonal components 2p+r p_r and -r p_z.
    basis = []
    for m in range(radial):
        v, d = poly(m, 2 * r * r - 1)
        basis.append((v, 4 * r * d))
    if w:
        x = np.maximum(0.0, (r - R) / (w * a))
        for m in range(rim):
            v, d = poly(m, 2 * x - 1)
            basis.append((x * v, np.where(r > R, (v + 2 * x * d) / (w * a), 0.0)))
        layer = np.exp(np.minimum((r - R) / a, 0))
        basis.append((layer, np.where(r < R, layer / a, 0.0)))
    A, B, C = [], [], []
    h = np.sqrt(q * r)
    for k in range(vertical + 1):
        g, dg = poly(2 * k, zeta)
        for f, df in basis:
            A.append(h * (2 * f + r * df) * g)
            B.append(h * r * f * dg / a)
            C.append(h * r * f * g)
    A, B, C = map(np.asarray, (A, B, C))
    stiffness = A @ A.T + B @ B.T
    mass = C @ C.T
    # Normalize in the energy norm. The target is the largest reciprocal.
    d = np.sqrt(np.diag(stiffness))
    scale = np.outer(d, d)
    inv, vec = eigh(mass / scale, stiffness / scale)
    x = vec[:, -1] / d
    val = 1 / inv[-1]
    assert abs((x @ stiffness @ x) / (x @ mass @ x) - val) < 1e-9
    return val


def check():
    print("V,ellipse_width,T,frequency_squared_before_rescale,excess_ratio,limit")
    for w in [0.0, 0.5, 1.0, 1.5, 2.0]:
        target = ellipe(1 - w * w) - w * pi / 4
        assert target >= pi / 4 - 1e-15
        for V in [0.256, 0.128, 0.064, 0.032, 0.016, 0.008, 0.004, 0.002]:
            T = brentq(lambda t: body(t, w)[0] - V, 1e-6, 0.18, xtol=2e-15)
            volume, surface, _ = body(T, w)
            assert abs(volume - V) < 1e-12
            coarse = ritz(T, w, 26)
            val = ritz(T, w, 34)
            enriched = ritz(T, w, 34, radial=7, rim=5, vertical=3)
            assert abs(coarse - val) < 2e-10
            assert enriched <= val + 2e-10
            J = surface * enriched
            ratio = (J - 2 * pi * BASE) / (2 * BASE * V)
            print(f"{V:.3f},{w:g},{T:.10f},{enriched:.10f},{ratio:.9f},{target:.9f}")
            if not w:
                assert abs(enriched - BASE) < 1e-10
                assert abs(ratio - (1 + T) ** 1.5) < 1e-8
            if V == 0.002:
                assert abs(ratio - target) < 0.002
            if w == 1.0 and V == 0.256:
                # A vertical degree of freedom makes a measurable change.
                assert ritz(T, w, 34, vertical=0) - val > 1e-7


if __name__ == "__main__":
    check()
