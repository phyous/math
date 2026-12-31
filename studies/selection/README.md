# Sharp weighted regression selection from four thirds of the dimension

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/selection.pdf) · [Review](review.md) · [Lean](../../formal/Selection.lean)

Suppose the best linear model with six inputs scores 3 on a scale where lower error is better. Pick and reweight just eight examples and you can get as close to 5 as you like or do better. Some datasets force that gap.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py selection` and `lean formal/Selection.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

We tested all 32,768 graphs on six named points. In 60 cases a simple three-way choice failed and a larger mix worked. We also checked 15,401 ways to distribute the budget around a cycle and tried 80 ways to extend the exceptional configuration.

The selection sees all labels and can set positive training weights. The comparison uses squared error on the original dataset. It gives no guarantee on future examples or computation time.

We verify six inequalities for the dimension reduction, graph rounding, exceptional four-dimensional fit and variance bound.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
