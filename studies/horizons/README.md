# A sharp endpoint bound for three early-universe length scales and its failure under recombination feedback

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/horizons.pdf) · [Review](review.md) · [Lean](../../formal/Horizons.lean)

To shrink three early-universe lengths by 7%, a simplified calculation needs at least 22.3% of the total energy in a new component. When we let the gas react, a model with 14.35% achieved the same reductions.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py horizons` and `lean formal/Horizons.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py
```

CAMB calculations at three table resolutions match all three target reductions to within one part in a million. In that example the predicted angle of the sound pattern is 6.95% too small compared with the reference. The example fails that extra test.

The sharp bound is conditional on frozen ionization and a conserved component with bounded pressure. The lower-share example uses CAMB background calculations. Neither value is a measurement or a fit to the sky.

Proves the weighted single-crossing comparison for finite rational sums and checks the squared-length identity. The continuum proof and CAMB calculations are separate.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
