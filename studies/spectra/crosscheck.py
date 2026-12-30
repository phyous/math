# /// script
# requires-python = ">=3.12"
# dependencies = ["scipy==1.18.1", "numpy==2.6.0"]
# ///
"""Additional check from a different formulation. Run from the study directory."""

import runpy
from fractions import Fraction as F

import numpy as np
from scipy.optimize import linprog

# fit the entire raw HD observation design by LP. max dm for which all spectra can read zero
s = runpy.run_path("check.py")
for m in [11, 10]:
    K = np.array(s["sens"][:m], float)
    x = np.array(s["wave"][:m], float)
    z = np.array(s["z"], float)
    n = len(z)
    # col 0: d, 1:m+1 lab, n intercepts, n tilts, n*m distortion terms
    width = 1 + m + 2 * n + m * n

    def v(j, width=width):
        return np.eye(1, width, j).ravel()

    A = []
    B = []

    def add(row, b, A=A, B=B):
        A.extend((row, -row))
        B.extend((b, b))

    for i, a in enumerate(z):
        xx = x * (1 + a)
        r = (a - z[0]) / (z[-1] - z[0])
        for j in range(m):
            add(
                v(0) * r * K[j]
                + v(1 + j)
                + v(1 + m + i)
                + (xx[j] - xx[0]) * v(1 + m + n + i)
                + v(1 + m + 2 * n + i * m + j),
                1,
            )
            for k in range(j):
                add(
                    v(1 + m + 2 * n + i * m + j) - v(1 + m + 2 * n + i * m + k),
                    0.2 * abs(xx[j] - xx[k]),
                )
    res = linprog(
        -v(0),
        A_ub=A,
        b_ub=B,
        bounds=[(None, None)] * (1 + m + n)
        + [(-0.2, 0.2)] * n
        + [(None, None)] * (m * n),
        method="highs",
    )
    assert res.success
    exact = s["optimum"](s["secants"](range(m), F(1), F(1, 5)))[0]
    assert abs(-res.fun - float(exact)) < 1e-8
    print("independent HD calibration", m, len(A), "constraints", -res.fun)
