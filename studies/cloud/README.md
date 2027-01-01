# Global viscous evolution of localized Gaussian Beltrami fields, persistent knots and a sharp nonlinear test

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/cloud.pdf) · [Review](review.md) · [Lean](../../formal/Cloud.lean)

With probability one, a large enough cutoff gives a smooth flow for all time even as the wave strength grows like the square root of the logarithm of its radius, with a small enough coefficient. A positive density of regions keeps its knotted flow patterns for a time growing like the logarithm of the radius.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py cloud` and `lean formal/Cloud.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Exact sphere moments check the one-point covariance. Two calculations agree on the variance at 15 radii. Another Fourier calculation tests 108 contributions to the local pressure calculation.

The cutoff shape is fixed. The radius needed varies with the random sample. The knots describe the velocity and vorticity at each instant. The theorem does not track an individual fluid particle or locate a threshold for blowup.

Seven algebraic proofs check the spectral weight, spin overlap, moments, local test and polynomial bounds behind the variance estimate.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
