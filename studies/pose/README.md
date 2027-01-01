# Five paired distances identify every planar pose with a circle and an ellipse

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/pose.pdf) · [Review](review.md) · [Lean](../../formal/Pose.lean)

For a robot moving in a plane, four fixed pairs of tags and anchors always leave some poses ambiguous. Five distances can determine position and heading everywhere. Our layout pairs tags on a circle with anchors on an ellipse.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py pose` and `lean formal/Pose.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

All 126 ways of keeping five of nine pairs recover three test poses exactly. The replay also recovers a pose for all 36 ways of placing two wrong readings. With eight pairs it builds an ambiguity.

This counts distance readings in an ideal flat room. Exact recovery assumes precise geometry and exact good readings. We bound noise effects for the complete regular layout. Calibration errors can invalidate the guarantee over an unlimited area.

Checks the polynomial identity for pairs of poses, the circle and ellipse formula, and a four-reading ambiguity. The universal lower bound also uses dimension and continuity arguments in the paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. The 31 December revision included review by Claude.
