# /// script
# requires-python = ">=3.12"
# dependencies = ["scipy==1.18.1", "numpy==2.6.0"]
# ///
"""Additional check from a different formulation. Run from the study directory."""

import runpy

import numpy as np

# plate tensor arbitrary depth, independent 6-pt Gauss integral
p = runpy.run_path("check.py")
for w in [p["WORD"], p["BASE"]]:
    w = w[::-1] + w
    z = np.repeat(np.arange(len(w)) - len(w) / 2 + 0.5, 6)
    x, g = np.polynomial.legendre.leggauss(6)
    z = (z + 0.5 * np.tile(x, len(w))) * 2 / len(w)
    g = np.tile(g, len(w)) / len(w)
    ang = np.repeat(np.array(list(map(int, w))) * np.pi / 4, 6)
    u = np.arange(97) * np.pi / 97
    c = np.cos(ang[None, :] - u[:, None])
    s = np.sin(ang[None, :] - u[:, None])
    Q = 9 * c**4 + 4 * s**4 + 2.5 * s * s * c * c
    spread = []
    for d in (0, 1, 2):
        mem = Q @ (g * z**d * (1 + 0.3 * z + 0.4 * z * z - 0.25 * z**3))
        spread.append(np.ptp(mem))
    print("tensor", len(w), spread)
    assert (max(spread) < 1e-12) == (len(w) == 128)
