# Sharp shear coverage and mass bounds for spherical lenses with a common stellar potential

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/sheargap.pdf) · [Review](review.md) · [Lean](../../formal/Sheargap.lean)

In a benchmark with two Hubble constants 8.47% apart, the dividing line for exact shear coverage extending to infinity is about 14.83136 stellar radii. Starting closer rules out the pair. Starting farther out allows smooth examples. One pair agrees from radius 16 outward even with 27% of its projected mass in that region.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py sheargap` and `lean formal/Sheargap.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py && uv run --python 3.12 challenge.py
```

Interval arithmetic verifies twelve nonlinear systems and inequalities over all radii. A separate smooth example solves fifteen equations and matches the shear throughout the observed part of the halo.

The threshold is specific to a spherical three-image benchmark, its prescribed local image transformations, one fixed delay and exact continuous shear. The stellar potential is held fixed. No survey data or equilibrium law for the remaining matter enter the test.

Checks the delay and flux algebra, elimination of the unknown source position, the change of variables for exceptional responses, the cusp identity and four pointwise moment bounds.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
