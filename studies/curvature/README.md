# Strict slowdown outside an exponentially small set of weak shear amplitudes

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/curvature.pdf) · [Review](review.md) · [Lean](../../formal/Curvature.lean)

For a fixed analytic shear with inversion symmetry and a front direction satisfying a Diophantine condition, stronger curvature smoothing strictly lowers the modeled flame speed for every positive diffusivity, apart from an exponentially small set of weak flow amplitudes.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py curvature` and `lean formal/Curvature.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py && uv run --python 3.12 challenge.py
```

At amplitude 10⁻⁶, a direct Fourier interval calculation bounds the speed loss at diffusivity 10⁻²⁰ between 1.54794142 and 1.54794146 times 10⁻⁵².

The proof assumes an analytic shear and a Diophantine direction. It does not settle whether the exceptional set can contain an actual failure of slowdown. The asymptotic threshold is unspecified.

Five algebraic checks cover two Newton recursions, the complex multiplier, an excluded interval length and the residual inequality.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
