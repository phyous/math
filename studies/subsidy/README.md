# Outside subsidies and welfare under obvious strategyproofness

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/subsidy.pdf) · [Review](review.md) · [Lean](../../formal/Subsidy.lean)

Even if bidders can pay one another, a self-financing rule can lose a factor of about log n divided by log log n in the worst case. We determine how this loss shrinks as outside funding grows.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py subsidy` and `lean formal/Subsidy.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Checks 75,332 threshold cases and 144 projections, and solves the three-bidder ascending auction exactly at 99 probabilities.

Bidders have one private value each and feasible groups can always drop members. The hardest distributions are constructed examples. The result uses two December preprints.

Seven proofs check the common winning price, a payment forced at zero, aggregation and funding bounds, and the gap in a small exact example.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
