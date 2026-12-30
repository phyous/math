# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0"]
# ///
"""Construct an indistinguishable pair for two irregularly spaced designs."""

import numpy as np
from numpy.polynomial import Polynomial as Poly


def realize(theta):
    n = len(theta) + 1
    p = Poly.fromroots(np.cos(theta))
    x = Poly([0.0, 1.0])
    stationary = ((1 - x * x) * p.deriv() - x * p).roots()
    assert (
        len(stationary) == n
        and np.isreal(stationary).all()
        and np.max(np.abs(stationary)) < 1
    )
    extrema = np.sqrt(1 - stationary**2) * p(stationary)
    j = np.argmax(np.abs(extrema))
    amp = extrema[j]
    stop = np.arccos(stationary[j])
    # d(stop)=-1. Form z^N (1+d), z=exp(-i theta).
    v = Poly([1])
    for a in np.cos(theta):
        v *= Poly([0.5, -a, 0.5])
    laurent = Poly([0.0] * n + [1.0]) - v * Poly([1, 0, -1]) / (2j * amp)
    unit = np.exp(-1j * stop)
    rest, r = divmod(laurent, Poly.fromroots([unit, unit]))
    assert np.max(np.abs(r.coef)) < 1e-10
    inside = [z for z in rest.roots() if abs(z) < 1 - 1e-8]
    assert len(inside) == n - 1
    f = Poly.fromroots([unit] + inside)
    f = f / f(1.0)
    u = np.stack([f.coef.real, f.coef.imag])
    # Remove one slow line at a time, starting from the top coefficient.
    layers = []
    while u.shape[1] > 1:
        v = u[:, -1] / np.linalg.norm(u[:, -1])
        Q = np.outer(v, v)
        P = np.eye(2) - Q
        assert np.linalg.norm(Q @ u[:, 0]) < 1e-8
        layers.append((P, Q))
        u = P @ u[:, :-1] + Q @ u[:, 1:]
    assert np.max(abs(u[:, 0] - [1, 0])) < 1e-8

    # Test the two physical stacks, without using their expanded polynomials.
    def gap(w):
        z = np.exp(-1j * w)
        v0 = v1 = np.array([1.0, 0.0])
        for P, Q in reversed(layers):
            v0 = (P + z * Q) @ v0
            v1 = (Q + z * P) @ v1
        return abs(np.linalg.det([v0, v1]))

    alias = max(map(gap, theta))
    blind = gap(stop)
    assert alias < 1e-8 and abs(blind - 1) < 1e-8
    err = max(
        abs(gap(t) - abs(np.sin(t) * p(np.cos(t)) / amp))
        for t in np.linspace(0, np.pi, 401)
    )
    assert err < 1e-8
    print("chosen channels", theta, "worst mismatch", alias)
    print("blind angle", stop, "mismatch", blind, "max curve error", err)


if __name__ == "__main__":
    for sample in [
        [0.17, 0.42, 0.88, 1.24, 1.83, 2.89],
        [0.55, 0.59, 0.7, 0.74, 0.79, 0.85],
    ]:
        realize(np.array(sample))
