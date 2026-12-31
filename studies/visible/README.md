# A local frequency correction and directional concentration for two-point visibility

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/visible.pdf) · [Review](review.md) · [Lean](../../formal/Visible.lean)

Keep the grid points you can see from two neighboring spots. We found a missing factor in a recent formula. With it, almost all the scattered light near the center of the ideal pattern falls on a line perpendicular to the two viewpoints.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py visible` and `lean formal/Visible.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

We counted 161 allowed cells in a 15-by-15 test. The two predicted intensity numerators are about 0.382 and 2.618. A direct calculation at 1,189 frequencies agrees with the correction. Lean verifies the polynomial disagreement exactly.

An infinite square grid and an ideal mathematical diffraction pattern. We take the infinite-grid limit first and remove the central peak. The numbers do not measure the performance of a physical detector.

Counts the 161 cells in the local example, computes the pair differences and verifies that the two predicted numerators differ by a quantity whose square is five. The asymptotic results use the written proof.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
