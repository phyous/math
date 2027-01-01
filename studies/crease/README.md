# Sharp fixed and sequential recovery of a quartic crease and the mass captured by a planar shock

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/crease.pdf) · [Review](review.md) · [Lean](../../formal/Crease.lean)

In the local model, detecting a new crease can take far fewer readings than measuring it. With five smooth derivatives and exact readings, doubling the sample budget cuts the error scale by a factor of 16 when each reading guides the next.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py crease` and `lean formal/Crease.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Exact polynomial bounds show how a crease evades entire columns of measurements. Twenty-seven independently mapped material polygons match the captured-mass formula to relative error below one part in ten million.

The sharp rates are for a local class of optical potentials with a known crossing direction, point samples and unrestricted computation. The black hole interpretation relies on a proposed spacetime construction. The hard examples are optical models.

Six lemmas check the auxiliary curvature identity, quartic remainders, endpoint discrepancy bound, calibration monotonicity and localization powers.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
