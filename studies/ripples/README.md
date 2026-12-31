# Isolated standing-wave triads and a missing sign in deep-water continuation

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/ripples.pdf) · [Review](review.md) · [Lean](../../formal/Ripples.lean)

A standing wave that seemed to be missing continues a branch Guan already computed. Where the first wave peaks, two others pull the water below its resting level. Requiring a positive height there hides this orientation.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py ripples` and `lean formal/Ripples.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && PYTHONDONTWRITEBYTECODE=1 uv run --python 3.12 branches.py
```

The limiting height is −0.350784 times the first wave. In the published geometry, doubling the cutoff in the nonlinear solver takes the off-grid residual from 2.32 × 10⁻⁹ to 9.25 × 10⁻¹⁵.

We proved a formal expansion and existence in fixed Fourier truncations. Translations relate sign choices. Convergence and stability in the full fluid remain open.

Checks the endpoint identity, both resonance polynomials, the amplitude balances and the reduced linearization. The isolation and continuation arguments use separate proofs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
