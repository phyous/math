# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0"]
# ///
"""Independent checks of the phase and the short-chord response.

Real symmetric eigendecomposition in the mass basis. No ordered-series
or point-insertion routine is used to generate probabilities.
"""

import numpy as np

d = np.array([-0.5, -0.17, 0.5])
w = np.array([0.69, 0.22, 0.09])
e = np.sqrt(w)
P = np.outer(e, e)
diff = w[-1] - w[0]
m3 = w @ ((d - w @ d) ** 3)


def probability(lam, layers, k):
    a = np.broadcast_to(e, (len(lam), 3)).copy()
    for length, value in layers:
        H = lam[:, None, None] * np.diag(d) + (value * lam ** (-k))[:, None, None] * P
        vals, Q = np.linalg.eigh(H)
        a = np.einsum(
            "tij,tj->ti", Q, np.exp(-1j * vals * length) * np.einsum("tij,ti->tj", Q, a)
        )
    return abs(a @ e) ** 2


def extreme(n, k):
    # Non-palindromic profile. The integrated phase exceeds two full turns.
    layers = [(0.12, 2), (0.4, 53), (0.26, 9), (0.22, 0.5)]
    integral = sum(x * v for x, v in layers)
    assert abs(diff * integral) > 4 * np.pi
    lam = (np.arange(n) + n + 0.5) * (np.pi / 4)
    obs = probability(lam, layers, k)
    if k:
        null = abs(np.exp(-1j * lam[:, None] * d) @ w) ** 2
        obs = (obs - null) * lam
    phase = 1j * diff * integral
    predicted = w[0] * w[-1] * (phase if k else np.exp(phase))
    return abs(np.mean(obs * np.exp(-1j * lam)) - predicted)


def near_surface(L, k):
    # Each row is a channel with three atoms. Compare two different
    # nonsymmetric profiles on a chord of physical length L.
    lam = np.array([[1.1, 1.15, 1.25], [2.3, 2.4, 2.65]])
    wt = np.array([0.2, 0.35, 0.45])
    g = [(0.2 * L, 3.0), (0.3 * L, 1.3), (0.5 * L, 2.5)]
    ref = [(L, 0.6)]
    delta = (probability(lam.ravel(), g, k) - probability(lam.ravel(), ref, k)).reshape(
        2, -1
    ) @ wt
    # Q-term cancels against the moment of h^2 lambda^2.
    C = lam ** (2 - 2 * k) @ wt
    a = np.array([C[1], -C[0]])
    obs = (a @ delta) / (a @ (lam ** (3 - k) @ wt))

    # Exact integral of x(1-x) times the potential difference on [0,1].
    def prim(x):
        return x * x / 2 - x**3 / 3

    z = 0.0
    moment = 0.0
    for width, v in g:
        moment += (v - 0.6) * (prim(z + width / L) - prim(z))
        z += width / L
    return abs(obs / (-m3 * L**4 * moment) - 1)


for k in [0, 1]:
    phase_err = [extreme(n, k) for n in (2048, 16384, 65536)]
    surface_err = [near_surface(L, k) for L in (0.20, 0.10, 0.05, 0.025)]
    print("h = lambda^", -k)
    print("absolute complex phase errors", *[f"{v:.6g}" for v in phase_err])
    print("relative short chord errors", *[f"{v:.6g}" for v in surface_err])
    assert phase_err[-1] < 0.001 and phase_err[-1] < phase_err[0]
    assert surface_err[-1] < 0.003 and surface_err[-1] < surface_err[0] / 30
