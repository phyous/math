# Abrupt mixing from deterministic starts for dense random ridges and nonlinear Langevin sectors

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/burnin.pdf) · [Review](review.md) · [Lean](../../formal/Burnin.lean)

Yes. Even a sampler started at the most likely point can remain far from equilibrium for a time that grows with dimension, then get close in a much shorter interval. We prove this for a dense random model and two families of nonlinear models.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py burnin` and `lean formal/Burnin.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py && uv run --python 3.12 challenge.py
```

Checks 15,625 exact products of contractions, 680 scalar moment comparisons on two grids and five random designs.

This is a partial answer to a conjecture. The result concerns the algorithm’s own equilibrium and gives no stopping rule for one observed run. The random model has as many ridge directions as coordinates.

Checks a finite sequence of projection losses, two spectral estimates, a determinant identity, the weighted moment comparison and growth of ordered lengths. The probabilistic and asymptotic arguments are in the paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
