# Extra centers for spherical means on generic quadratic cones and a counterexample to a nodal-set converse

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/conecenters.pdf) · [Review](review.md) · [Lean](../../formal/Conecenters.lean)

We found a cone of receivers with a blind spot. Adding either of two sensors still leaves something invisible. Adding both rules out every hidden object. This contradicts one direction of a published conjecture as printed.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py conecenters` and `lean formal/Conecenters.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

We checked polynomial ranks through degree 16 and integrated angular patterns directly. We tested successful sensor pairs, failed placements and the case where the sensor sits right on the support boundary.

Ideal spherical averages at all radii. The cone must satisfy a precise condition on the angular patterns it misses. The estimate covers only those patterns, with frequency weighting.

Checks two-row elimination, Taylor constants, the transfer matrix determinant and norm, and the numerical bounds. The analytic proof uses Greilhuber’s theorem separately.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
