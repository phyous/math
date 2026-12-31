# Two independent extremes in the excited cloud of a hyperbolic Bose gas

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/bose.pdf) · [Review](review.md) · [Lean](../../formal/Bose.lean)

We compared the busiest excited state in a model gas with the longest exchange cycle among excited particles. The gap between their typical sizes grows very slowly. The fluctuations of the two records become independent.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py bose` and `lean formal/Bose.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 --with mpmath==1.3.0 python check.py
```

We checked every permutation through seven particles and 64 pairs of thresholds. For seven particles one joint probability is 91.77%, while multiplying its two probabilities gives 89.79%. Independence only emerges in the limit.

An ideal, noninteracting gas at positive temperature on growing closed surfaces of curvature −1. Cycles refer to terms in a statistical calculation. Both records exclude the ground state.

Checks the seven-particle fraction, a small-cycle recurrence, finite geometric moments and a probability identity. The spectral analysis, limit laws and transfer use written arguments.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
