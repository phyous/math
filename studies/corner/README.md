# Sharp dimension thresholds for positive generalized-corner spherical designs

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/corner.pdf) · [Review](review.md) · [Lean](../../formal/Corner.lean)

For a family of symmetric unit quaternions, positive weights can average every polynomial in the rotation matrix entries through degree six. Some degree-seven polynomials always fail. This settles a 2025 question about the underlying sphere.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py corner` and `lean formal/Corner.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Two sign tests verify the four obstructions. A separate power-sum calculation reconstructs all four rules and checks 74 projections exactly. Using the wrong radial power preserves total weight but fails at degree twelve.

Positive weights only. Rules with some negative weights can go further. Every sample point has nonzero coordinates of equal magnitude apart from at most one exception. The rotation result uses polynomials in rotation matrix entries. We do not minimize sample counts.

Rules out all finite nonnegative solutions of the ten moment equations in four coordinates. Checks the four integer certificates and four constructions. The reduction to moments, projection and rotation argument are on paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. The 31 December revision included review by Claude.
