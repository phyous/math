# Positive scattering on cubic velocity grids and the full boundary of two relaxation rates

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/scatter.pdf) · [Review](review.md) · [Lean](../../formal/Scatter.lean)

We checked 75 velocity grids used to model collisions. On five, which are only three distinct shapes, one pattern can fade faster or slower than continuous scattering allows. The pattern is a fourth-order signal without its constant and stress parts.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py scatter` and `lean formal/Scatter.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py
```

Exact arithmetic certifies 2,022 pieces of the upper boundaries for 75 eligible squared radii through 100. Three indices go below the lower continuum limit. Two go above its upper limit. They represent three distinct shapes after rescaling.

One equal-mass collision block with symmetric probabilities and exact stress decay. The rates do not describe the raw fourth-order signal, which on a grid still contains constant and stress parts. We have no direct bound on the viscosity of a whole gas.

Checks both moment bounds for rational probability rows of any length, harmonic identities and the weighted inequality for a dual certificate. Python verifies the finite intervals. The limit theorems are written proofs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
