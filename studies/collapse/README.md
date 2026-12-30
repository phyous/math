# Exact stability windows for alternating four-ball inelastic collapse

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/collapse.pdf) · [Review](review.md) · [Lean](../../formal/Collapse.lean)

Earlier simulations followed a family of four-ball collisions up to n = 125. We derived the exact range of bounciness that keeps each pattern going after small nudges, however long the pattern.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py collapse` and `lean formal/Collapse.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

Integer powers bracket both edges for block lengths 2 through 125. A separate simulation recovers 1,280 successive collisions for length 20 by always selecting the first pair to meet.

Four equal balls move on a line with a fixed rebound fraction and instantaneous contacts. The result covers one family of impact orders. Other orders have different thresholds.

Checks the repeated collision matrix for every block length and the algebra behind the root and derivative tests. The stability and limiting arguments are written proofs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
