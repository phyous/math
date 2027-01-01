# Directional chord concentration and explicit inertia-dependent bands for the strong Eshelby conjecture

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/eshelby.pdf) · [Review](review.md) · [Lean](../../formal/Eshelby.lean)

For every orientation and every measured set of second moments, explicit new loading ranges force an ellipsoid. If the spread along the load is twice the common transverse spread and the axes align, the upper range starts at 0.673593 or earlier, compared with the general cutoff of 1.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py eshelby` and `lean formal/Eshelby.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Rational interval calculations enclose the optimized load boundaries at eight axial ratios. Direct volume and directional integrations agree for four boxes.

A range of intermediate loads remains open. The table optimizes a necessary angular condition, and does not establish that any other shape actually achieves its bounds.

Checks the rank inequality, cubic tangent bound, angular concentration, threshold comparison, orientation estimate and cubic tests in ordered rings.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
