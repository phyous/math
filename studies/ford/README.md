# First differences of Ford-circle densities and their limiting correlation

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/ford.pdf) · [Review](review.md) · [Lean](../../formal/Ford.lean)

We measured how much of a line falls inside a pattern of circles. A second reading, designed by Verjovsky, combines four lines. As both scans move, their changes have a limiting correlation of exactly one sixth. That value comes from his recipe, not the circles.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py ford` and `lean formal/Ford.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 --with numpy==2.6.0 python check.py
```

We compared two calculations. The first adds up the segments inside the circles. The second adds up repeating patterns. At a spacing of 12 the predicted correlation was 0.1182. The shorter scan gave 0.0801 and the longer one gave 0.1173. The one-sixth limit takes a growing spacing too.

We study changes between nearby scans, which is easier than the readings themselves. We change the inverse square root of the scan height. Both the scan range and the spacing grow under a stated limit. The full conjecture for single readings remains open here.

Checks six algebraic statements, including the frequency weights, matrix constants and normalization behind one sixth. The convergence and zeta arguments are written proofs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
