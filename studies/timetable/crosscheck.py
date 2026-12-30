# /// script
# requires-python = ">=3.12"
# dependencies = ["scipy==1.18.1", "numpy==2.6.0"]
# ///
"""Additional check from a different formulation. Run from the study directory."""

import itertools as it
import runpy
from fractions import Fraction as F
from random import Random

import numpy as np

# timetable, check independent rational grid finer by 2, weighted with fractions
t = runpy.run_path("check.py")
rng = Random(945)
n = 5
for _ in range(95):
    T = rng.randint(2, 5)
    graph = [(0, 1), (0, 2), (1, 3), (0, 4), (1, 2), (0, 3), (1, 4)]
    arcs = []
    for a, b in graph:
        if rng.randrange(2):
            a, b = b, a
        z = rng.randrange(T)
        arcs.append(
            (
                a,
                b,
                z,
                z + rng.randrange(3 * T),
                F(rng.randrange(5), rng.randrange(2, 9)),
            )
        )
    val = t["cover_solve"](5, T, arcs, 2)
    assert val == t["tree_solve"](T, arcs, [-1, 0, 1, 1, 1])
    # Independent half-unit phase costs by min over wrapped durations, no tightness pruning
    a = np.array(list(it.product(range(2 * T), repeat=4)))
    a = np.hstack((np.zeros((len(a), 1), int), a))
    c = np.zeros(len(a))
    for i, j, l, u, w in arcs:
        d = (a[:, j] - a[:, i]) / 2
        choices = np.array([d + m * T for m in range(5)])
        cost = np.min(
            np.where((l <= choices) & (choices <= u), choices * float(w), np.inf),
            axis=0,
        )
        c += cost
    assert (np.isinf(c.min()) and val is None) or abs(c.min() - float(val)) < 1e-9
print("timetable half-integer brute force 95 weighted graphs passed")
