# Hamiltonian approximation of motions on thin sets and the Guggisberg–Ziltener nonbarrier conjecture

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/motions.pdf) · [Review](review.md) · [Lean](../../formal/Motions.lean)

In a phase-space ball, removing a sufficiently thin closed set still leaves room for symplectic copies of balls almost as large as the original. This holds even if the removed points accumulate on the boundary.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py motions` and `lean formal/Motions.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Checks a nonzero action period in 816 loop configurations, 240 exact nonlinear shear and translation pairs and 2,650 steps of the error estimates.

Tracking is approximate and the velocities can be large. The dimension threshold for preserving the full width of the complement remains open outside the stated conditions.

Checks the dimension-step error budget, translation and residual bounds, and the compatibility of the explicit moving loop with a zero Hamiltonian value.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
