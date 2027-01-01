# Sharp small-volume minimization and uniform spectral reduction for convex Maxwell cavities

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/planar.pdf) · [Review](review.md) · [Lean](../../formal/Planar.lean)

On a thin disk with fixed wall area, a semicircular rim minimizes the leading increase in squared resonant frequency as volume rises from zero. That increase is about 21.5% smaller than for a circular cylinder.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py planar` and `lean formal/Planar.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py
```

A separate magnetic calculation allows variation across the gap. For 40 combinations of shape and volume it follows the predicted trends, with all five limiting ratios matched to within 0.002 at the smallest volume.

The model assumes perfect conduction and convexity. The coefficient describes the limit at small volume. The exact optimizer at positive volume and the global problem with no volume constraint remain open.

Seven lemmas verify algebra for the two spectral estimates, the edge energy and the sharp rim inequality.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
