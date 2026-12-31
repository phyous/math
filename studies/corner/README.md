# Sharp dimension thresholds for positive generalized-corner spherical designs

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/corner.pdf) · [Review](review.md) · [Lean](../../formal/Corner.lean)

When we average over all 3D rotations using a common family of symmetric samples, we can get every degree-six formula right. Some degree-seven formulas always fail. We found the exact limits in higher dimensions too.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py corner` and `lean formal/Corner.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

Two different tests certify the signs on continuous intervals. Four exact weight calculations reach the stated limits. A tempting alternative to the last test fails at a point between two values that both look safe.

Positive weights and points whose nonzero coordinates have equal magnitude apart from at most one exception. The rotation result uses polynomials in rotation matrix entries. We do not minimize sample counts.

Checks all four separating polynomials by exact integer subdivision and all four endpoint constructions by positive integer moment identities. Projection, symmetry and the interpretation for rotations use written arguments.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
