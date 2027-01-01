# /// script
# requires-python = ">=3.12"
# dependencies = ["scipy==1.18.1", "numpy==2.6.0"]
# ///
"""An independent discrete-ordinates check of the angular constants.
The quadrature mesh and spectral truncation are numerical approximations.
Run with uv run --python 3.12 transport.py.
"""

from math import comb, pi, sqrt

import numpy as np
from numpy.polynomial.legendre import legvander
from scipy.linalg import eig, solve
from scipy.special import roots_legendre


def decays(mu, kernel):
    m = len(mu) // 2
    A = (np.eye(2 * m) - kernel) / mu[:, None]
    vals, V = eig(A)
    idx = np.argsort(vals.real)[: m - 1]
    assert np.all(vals[idx].real < -0.01) and max(abs(vals[idx].imag)) < 1e-8
    assert abs(np.sort(vals.real)[m - 1]) < 0.001
    return -vals[idx].real, V[:, idx].real


def HG(g, m):
    # Separate Gauss rules on the inward and outward hemispheres.
    x, w = roots_legendre(m)
    x = (1 + x) / 2
    w = w / 4
    mu = np.r_[-x, x]
    p = np.r_[w, w]
    # Integrating HG over azimuth gives its Legendre series.
    # Truncate where row masses and first moments are exact by quadrature.
    L = 2 * m - 2
    P = legvander(mu, L)
    j = np.arange(L + 1)
    beta = (2 * j + 1) * g**j
    K = (P * beta) @ P.T * p
    pole = (P @ beta) * p
    assert np.max(abs(K.sum(1) - 1)) < 1e-9 and np.max(abs(K @ mu - g * mu)) < 1e-9
    assert min(np.min(K), np.min(pole)) > 0
    ell = 1 / (1 - g)
    # The harmonic equation is mu V' = (I-K) V.
    # Its linearly growing solution is y + ell*mu + a constant, plus
    # decaying modes. Choose the free amplitudes by the outgoing trace.
    rates, V = decays(mu, K)
    c = solve(np.c_[np.ones(m), V[:m]], ell * x)
    A = V * c[1:]
    H = ell * mu + c[0] + A.sum(1)
    J = (w * x) @ H[m:]
    assert max(abs(H[:m])) < 1e-10 and min(H[m:]) > 0 and abs(3 * J - ell) < 1e-8
    q = (w * x * x) @ H[m:] / J
    assert abs(c[0] / ell - q) < 1e-9
    # Integrate the exponential first length at the pole.
    poleH = pole @ (1 + c[0] + ell * mu + A @ (1 / (1 + rates)))
    # At incoming cosine x_i evaluate the mean V(x_i E,s) for each
    # next direction s. Insert a mark on this direction.
    W = (
        x[:, None]
        + c[0]
        + ell * mu[None, :]
        + (1 / (1 + x[:, None] * rates[None, :])) @ A.T
    )
    assert np.max(np.abs(np.sum(K[m:] * W, axis=1) - H[m:])) < 2e-9
    qprev = (w * x) @ ((K[m:] * W) @ mu) / J
    ret = poleH / sqrt(4 * pi * ell / 3)
    return np.array([poleH, ret, q, qprev])


def isotropic_tilt(k, m):
    # For g=0 and kappa=k, D=1+a solves the tilted isotropic equation.
    # At k=0 use the continuous limits. The effective vertical mark is
    # sinh(kU)/k for U uniform on [-1,1] in stationarity.
    D = k / np.tanh(k) if k else 1.0
    nu = k / np.sinh(k) if k else 1.0
    z2 = (D / nu**2 - 1) / k**2 if k else 2 / 3
    b = k * z2
    x2 = 2 * D / nu**4 - 2 * z2 - b * b if k else z2
    u, p = roots_legendre(m)
    u = (1 + u) / 2
    p = p / 4
    x = np.sinh(k * u) / k if k else u
    mu = np.r_[-x, x]
    weights = np.r_[p, p]
    assert abs(2 * weights @ mu**2 - z2) < 1e-10
    rates, V = decays(mu, np.broadcast_to(weights, (2 * m, 2 * m)))
    c = solve(np.c_[np.ones(m), V[:m]], x)
    M = weights @ (V * c[1:])

    def ordinate_H(y):
        # The ray with mark y enters a spatial average of V at first depth y E.
        return y + c[0] + (1 / (1 + y[..., None] * rates)) @ M

    # Projected first-passage generating function and Spitzer identity.
    # t=tan(theta)/y, with 2 log(sin(theta)) integrated analytically.
    q, r = roots_legendre(6 * m)
    theta = (1 + q) * pi / 4

    def harmonic(y):
        t = np.tan(theta)[None, :] / y[:, None]
        if k:
            w = np.sqrt(abs(t * t - k * k))
            z = w / D
            mask = t > k
            phi = np.ones_like(t) / D
            branch = mask & (w != 0)
            phi[branch] = np.arctan(z[branch]) / w[branch]
            branch = (~mask) & (w != 0)
            phi[branch] = np.arctanh(z[branch]) / w[branch]
        else:
            phi = np.arctan(t) / t
        v = 1 - phi
        # Avoid cancellation in the small frequency range.
        tiny = t * x[-1] < 0.025
        l = (t[tiny, None] * x[None, :]) ** 2
        v[tiny] = (l / (1 + l)) @ (2 * p)
        return sqrt(2 * z2) * np.exp(-np.log(v / np.sin(theta) ** 2) @ r / 4)

    h = harmonic(np.r_[1 / D, x])
    J = (x * p / (1 + (k * x) ** 2)) @ h[1:]
    pole = h[0]
    pole2 = ordinate_H(np.asarray(1 / D))
    # Test J without the projected mark-density shortcut. Integrate in
    # the original sphere coordinates of vertical cosine and azimuth.
    theta = (1 + q) * pi / 2
    J2 = 0
    for z, w in zip(u, p):
        y = z / (D - k * sqrt(1 - z * z) * np.cos(theta))
        J2 += w * (y * ordinate_H(y)) @ (r / 2) / D
    # The raw angular stationary law for this kernel is pi/λ.
    # Check the tilt dispersion derivatives separately in pole coordinates.
    L = D - k * q
    assert abs(np.dot(r / 2, 1 / L) - 1) < 1e-10
    assert abs(np.dot(r / 2, q / L**2) - b) < 1e-8
    assert abs(np.dot(r / 2, (1 - q * q) / L**3) - z2) < 1e-8
    assert abs(np.dot(r, q * q / L**3) - b * b - x2) < 1e-7
    assert abs(J - J2) < 5e-8 and abs(pole2 - pole) < 5e-8
    C = sqrt(2 / pi) * pole * J / (2 * pi * sqrt(x2) * z2**2)
    return np.array([D - 1, b, pole, J, C]), np.array([pole2 - pole, J2 - J])


if __name__ == "__main__":
    np.set_printoptions(precision=10)
    assert 2 * comb(800, 400) * 1000 > 4**400 * 56
    print(
        "Survival above 400 at normal launch, g=0, exact lower bound",
        2 * comb(800, 400) / 4**400,
    )
    print(
        "g, quadrature order, H(1), scaled return constant, limiting means of Q and Q', order difference"
    )
    for g, n in [(0, 32), (0.5, 48), (0.9, 156), (0.95, 296)]:
        X, Y = HG(g, n), HG(g, n * 5 // 4)
        assert max(abs(X - Y)) < 2e-7
        assert Y[2] > 2 / 3 and Y[2] > Y[3] > 0
        if not g:
            assert abs(Y[3] - 0.25) < 2e-10 and abs(Y[1] - 0.82027821) < 1e-8
        print(g, n * 5 // 4, Y, max(abs(X - Y)))
    print("kappa, absorption, drift, tilted H, J, C, method discrepancy in H and J")
    for k in [0, 0.05, 0.6, 1.2, 2.0]:
        X, dX = isotropic_tilt(k, 56)
        Y, dY = isotropic_tilt(k, 80)
        assert max(abs(X - Y)) < 5e-8
        print(k, Y, dY)
