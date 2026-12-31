# An exponential advantage for adaptive signs in recovery from noisy Lipschitz measurements

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/critical.pdf) · [Review](review.md) · [Lean](../../formal/Critical.lean)

With the same limit on noise, choosing each question after the previous answer can beat even a fixed list that returns numbers. At the critical noise level the fixed list grows faster than any exponential in the dimension. An adaptive list needs at most an exponential number of yes-or-no answers.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py critical` and `lean formal/Critical.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && uv run --python 3.12 supports.py && uv run --python 3.12 challenge.py
```

Constructs complete noisy decision trees for 109 finite input sets with rational arithmetic. Separately checks tilted distributions and 432 small convex regions of possible weighted averages.

The queries may use arbitrary functions with a fixed sensitivity limit. Noise is bounded on every reading. The proof counts readings and can require an impractical amount of computation. It leaves the exact rate open at fixed positive noise.

Checks the algebra of the tilts and the geometric margins, the sign and counting steps and the support estimate. The measure partitions and the limiting results are on paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
