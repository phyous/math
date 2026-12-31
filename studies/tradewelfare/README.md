# Sharp deterministic gains from Bayesian trade with two seller costs

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/tradewelfare.pdf) · [Review](review.md) · [Lean](../../formal/Tradewelfare.lean)

With two equally likely production costs, a deterministic sale can always capture three quarters of the possible gains from trade. Even a single product can come arbitrarily close to losing the other quarter, while a lottery recovers nearly everything.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py tradewelfare` and `lean formal/Tradewelfare.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && uv run --python 3.12 challenge.py
```

The exact checks cover 158 small searches, 675 graph contracts and 150 heterogeneous markets. Another 426 tests find a profitable misreport after breaking a lottery. Separate optimization software checked 168 instances.

The costs are common across products, and the buyer and seller have independent private types with known probabilities. The fraction measures gains compared with no sale. It is a worst-case bound.

Proves the paired interval and efficiency inequalities, the exclusion of extra sales from payment bounds and a revenue cap for lists of low buyers. The incentive arguments and complexity reduction are on paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
