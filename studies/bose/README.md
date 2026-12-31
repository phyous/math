# Two independent extremes in the excited cloud of a hyperbolic Bose gas

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/bose.pdf) · [Review](review.md) · [Lean](../../formal/Bose.lean)

In an ideal gas on growing curved surfaces, we compared the busiest excited state with the longest excited exchange cycle. The gap grows very slowly. They become independent only in the limit. In models of a size one can simulate they stay strongly correlated.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py bose` and `lean formal/Bose.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 --with mpmath==1.3.0 python check.py
```

We checked every permutation through seven particles and 64 pairs of thresholds. For seven particles one joint probability is 91.77%, while multiplying its two probabilities gives 89.79%. In a model with about 34,000 energy states the two records still had a correlation of 0.57. Independence only emerges in the limit.

An ideal, noninteracting gas at positive temperature on growing closed surfaces of curvature −1. Cycles refer to terms in a statistical calculation. Both records exclude the ground state. The independence is a limit law and the approach to it is very slow.

Checks the seven-particle fraction, a small-cycle recurrence, finite geometric moments and a probability identity. The spectral analysis, limit laws and transfer use written arguments.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
