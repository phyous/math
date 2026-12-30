# Exact loss minimization with few extra lines in unit electrical networks

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/radial.pdf) · [Review](review.md) · [Lean](../../formal/Radial.lean)

We showed how a grid with few spare lines can hide a hard search problem. Even with identical cables and homes, picking switches to waste the least power can encode finding a group of people who all know each other.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py radial` and `lean formal/Radial.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

All 4,096 small systems of pair constraints give the expected solution counts. The separate electrical test computes losses for every one of 3,723 spanning trees on two small grids.

This is a parameterized hardness theorem for the standard squared-current model. It applies in the worst case and leaves room for fast practical algorithms and approximations. It assumes no voltage or line-capacity constraints.

Verifies the squared-current decomposition on each network layer, the integer tag constraint and the equality of all positively weighted label copies from the two moment equations. The graph reduction is in the paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
