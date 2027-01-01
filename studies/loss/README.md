# Sharp additive asymptotics for separate sales and bundling with independent item values

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/loss.pdf) · [Review](review.md) · [Lean](../../formal/Loss.lean)

For a single buyer, the worst revenue ratio grows like the natural logarithm of the item count. The correction also grows, as slowly as taking the logarithm three times. One price for everything can achieve this worst case to a vanishing absolute error.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py loss` and `lean formal/Loss.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && uv run --python 3.12 challenge.py
```

Exact posterior and incentive checks on 6,504 joint outcomes, exact price calculations through 64 goods and an independent numerical inversion of the bundle distribution.

These are asymptotic statements for independent values that add across goods. Even the third logarithm changes slowly. The finer expansion concerns one bundle price. A single exceptional item can break the guarantee about the menu’s extra return.

Ten proofs cover scalar revenue charging with negative residual allocations on finite grids and the optimal choice of one cap when its truncated mean matches separate revenue.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
