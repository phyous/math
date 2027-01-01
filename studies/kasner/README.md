# Nonlinear amplification of a scalar curvature response below the redshift threshold in vacuum collapse

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/kasner.pdf) · [Review](review.md) · [Lean](../../formal/Kasner.lean)

In explicit collapsing vacuum geometries, arbitrarily small initial disturbances can produce arbitrarily large changes in a measurement of fine curvature structure. The metric and ordinary curvature can still stay close to the reference solution.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py kasner` and `lean formal/Kasner.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run check.py && python3 challenge.py
```

Gaussian propagation checks the predicted gains for 36 wavefront and time combinations at four orders. A separate exact check tests the constraint correction on a torus.

The initial wave changes with the observation time. The test measures high curvature derivatives in a shrinking region. It does not verify the proposed counterexamples to cosmic censorship.

Six algebraic lemmas check the Kasner vacuum identities, transverse tides, gauge cancellation, screen contraction and rotation, and threshold conversion.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
