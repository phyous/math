# Positive scattering on cubic velocity grids and the full boundary of two relaxation rates

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/scatter.pdf) · [Review](review.md) · [Lean](../../formal/Scatter.lean)

On five of 75 grids a gas simulation can make a pattern fade faster or slower than continuous scattering allows. We found exactly which settings cause this and proved the effect disappears as directions fill the sphere evenly.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py scatter` and `lean formal/Scatter.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py
```

Exact arithmetic certifies 2,022 pieces of the upper boundaries for 75 eligible squared radii through 100. Three indices go below the lower continuum limit. Two go above its upper limit. They represent three distinct shapes after rescaling.

One equal-mass collision block with symmetric probabilities and exact stress decay. The fourth-order pattern has its lower components removed. We have no direct bound on the viscosity of a whole gas.

Checks both moment bounds for rational probability rows of any length, harmonic identities and the weighted inequality for a dual certificate. Python verifies the finite intervals. The limit theorems are written proofs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
