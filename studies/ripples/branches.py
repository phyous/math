# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0"]
# ///
"""Small-amplitude Fourier continuation with a second, off-grid residual.

This is numerical evidence about finite Fourier systems, not a convergence proof.
"""

import io
from contextlib import redirect_stdout
from itertools import product
from math import sqrt

import numpy as np
from check import geometry


def mesh(n):
    return min(
        i
        for i in (2**a * 3**b * 5**c for a, b, c in product(range(9), range(6), range(5)))
        if i >= n
    )


def values(spectrum):
    return np.fft.ifftn(spectrum, norm="forward").real


def solve(g, cut, eps, bsign=-1, csign=-1, oversample=4, taylor=6):
    a, b = g, g + 2
    prime = 19 if g == 2 else 11
    with redirect_stdout(io.StringIO()):
        k, l, w, B, C, S = geometry(a, b, g, prime)
    dim = (cut * (a + 1), cut * (b + 1), cut * (g + 1))
    n = tuple(mesh(oversample * c + 1) for c in dim)
    x, y, h = (
        np.rint(f * m).astype(int) for f, m in zip(np.ix_(*(np.fft.fftfreq(m) for m in n)), n)
    )
    r = np.hypot(k * x, l * y)
    safe = np.where(r == 0, 1.0, r)
    allowed = ((x - y) % 2 == 0) & ((y - h) % 2 == 0) & (r > 0)
    allowed &= (abs(x) <= dim[0]) & (abs(y) <= dim[1]) & (abs(h) <= dim[2])
    peaks = [(1, 1, 1), (a, b, g), (a + 1, b + 1, g + 1)]
    kernel = np.zeros(n, dtype=bool)
    for peak in peaks:
        ix = np.ix_(*[[-p, p] for p in peak])
        kernel[ix] = True
    mask = allowed & ~kernel
    den = 1 + r * r - (w * h) ** 2 / safe
    d = np.array([m[2] ** 2 * w / (8 * r[m[0], m[1], 0]) for m in peaks])
    cubic = -2 * S * d[0] / (B * C)
    B, C, S = bsign * B, csign * C, bsign * csign * S
    u, v = np.zeros(n), np.zeros(n)
    for it in range(21):
        A = eps * u
        P = eps * v
        for peak, weight in zip(peaks, (1, B, C)):
            ix = np.ix_(*[[-p, p] for p in peak])
            A[ix] += weight / 8
            P[ix] += np.array([-1, 1]) * weight * peak[2] * w / (8 * r[peak[0], peak[1], 0])
        # Surface elevation and potential scaled by amplitude epsilon.
        eta = values(A)
        ex, ey = values(1j * k * x * A), values(1j * l * y * A)
        exx, exy, eyy = (
            values(-((k * x) ** 2) * A),
            values(-k * x * l * y * A),
            values(-((l * y) ** 2) * A),
        )
        px, py, pz = values(-k * x * P), values(-l * y * P), values(1j * r * P)
        bz, bt = np.zeros(n), np.zeros(n)
        factor = eta
        modes = P
        for j in range(1, taylor + 1):
            modes = modes * r
            term = factor * values(1j * r * modes)
            bz += term
            bt += factor * values(-h * modes)
            pz += eps * term
            px += eps * factor * values(-k * x * modes)
            py += eps * factor * values(-l * y * modes)
            factor = factor * (eps * eta / (j + 1))
        norm = ex**2 + ey**2
        fade = np.expm1(-1.5 * np.log1p(eps * eps * norm))
        curvature = -(exx + eyy) * fade / eps - eps * (
            ey**2 * exx - 2 * ex * ey * exy + ex**2 * eyy
        ) * (1 + fade)
        F = np.fft.fftn(px * ex + py * ey - bz, norm="forward").imag + S * h * A
        G = (
            np.fft.fftn(
                (w + eps * S) * bt + 0.5 * (px**2 + py**2 + pz**2) + curvature, norm="forward"
            ).real
            - S * h * P
        )
        for axis in range(3):
            j = (-np.arange(n[axis])) % n[axis]
            F = (F + (-1 if axis == 2 else 1) * np.take(F, j, axis=axis)) / 2
            G = (G + np.take(G, j, axis=axis)) / 2
        D = G - h * w * F / safe
        projected = max(
            np.max(np.abs((h * w * u - r * v + F)[allowed])),
            np.max(np.abs(((1 + r * r) * u - w * h * v + G)[allowed])),
        )
        if projected < 1e-11:
            break
        new = np.zeros(n)
        new[mask] = -D[mask] / den[mask]
        newv = np.where(allowed, (w * h * new + F) / safe, 0)
        jacobian = np.array(
            [
                [cubic * C, cubic * B, 2 * d[0]],
                [2 * d[1] * S, cubic, 2 * d[1] * B],
                [cubic, 2 * d[2] * S, 2 * d[2] * C],
            ]
        )
        B, C, S = np.array([B, C, S]) + np.linalg.solve(jacobian, [D[m] for m in peaks])
        u, v = new, newv
        assert max(abs(B), abs(C), abs(S)) < 2, "Increase resolution or reduce amplitude"
    assert projected < 1e-11, projected
    amp = eta[0, 0, 0]
    result = np.array([B, C, S, amp])
    # Check the *unexpanded* equations at new points, including modes
    # outside the solver's projection. Taking a spatial difference in
    # the dynamic equation removes the uniform pressure.
    take = abs(A) + abs(P) > 1e-15
    ix, iy, iz = np.nonzero(take)
    X, Y, T = (k * x[ix, 0, 0], l * y[0, iy, 0], h[0, 0, iz])
    R = np.hypot(X, Y)

    def residual(xt, yt, tt):
        phase = np.exp(1j * (xt * X + yt * Y + tt * T))
        a = phase * eps * A[take]
        e = a.sum().real
        p = 1j * phase * eps * P[take] * np.exp(R * e)
        ex, ey, et = ((1j * q * a).sum().real for q in (X, Y, T))
        exx, exy, eyy = (-(q * a).sum().real for q in (X**2, X * Y, Y**2))
        px, py, pt = ((1j * q * p).sum().real for q in (X, Y, T))
        pz = (R * p).sum().real
        curv = ((1 + ey**2) * exx - 2 * ex * ey * exy + (1 + ex**2) * eyy) / (
            1 + ex**2 + ey**2
        ) ** 1.5
        return np.array(
            [
                (w + eps * S) * et + px * ex + py * ey - pz,
                (w + eps * S) * pt + 0.5 * (px**2 + py**2 + pz**2) + e - curv,
            ]
        )

    diff = []
    for i in range(1, 33):
        f1, g1 = residual(i * sqrt(2), i * sqrt(3), i * sqrt(5))
        f2, g2 = residual(i * sqrt(7), i * sqrt(11), i * sqrt(5))
        diff.extend([f1, f2, g1 - g2])
    rms = float(np.sqrt(np.mean(np.square(diff))))
    print(
        f"{g=} {cut=} {n=} {eps=} iterations {it} "
        f"B {B:.9f} C {C:.9f} S {S:.9f} H/eps {amp:.9f} "
        f"projected/eps² {projected:.3g} off-grid RMS {rms:.3g}",
        flush=True,
    )
    return result, rms


def main():
    assert __debug__
    for g in (2, 3):
        a, err = solve(g, 2, 0.001)
        alt, _ = solve(g, 2, 0.001, oversample=6, taylor=9)
        assert max(abs(a - alt)) < 1e-9
        b, better = solve(g, 4, 0.001)
        assert max(abs(a - b)) < 1e-4 and better < err / 100
        assert b[0] < 0 and b[1] < 0 and b[2] > 0 and b[3] < 0
        c, _ = solve(g, 2, 0.0005)
        assert c[0] < 0 and c[1] < 0
        # Translating half a period of the first coordinate flips the
        # sign of the fundamental. At g=3 all three modes have space-time
        # parity (odd, odd, even). At g=2 they are (odd, even, odd).
        t, _ = solve(g, 2, -0.001, (-1) ** g, (-1) ** (g + 1))
        assert max(abs(t[:3] - a[:3] * [(-1) ** (g + 1), (-1) ** (g + 2), -1])) < 1e-9


if __name__ == "__main__":
    main()
