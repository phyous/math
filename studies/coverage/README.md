# Exact one-step coverage at every budget in a connected network

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/coverage.pdf) · [Review](review.md) · [Lean](../../formal/Coverage.lean)

We give an exact guarantee for every network size and budget. In a connected group of 100, choosing 35 people well always reaches at least 85 including the messengers. Some networks make 86 impossible.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py coverage` and `lean formal/Coverage.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

We checked every tree shape from four to thirteen people and all 26,704 connected networks on six labeled people. We also checked 1,840 larger examples. At 100 people and 39 messengers, extending the earlier rule beyond its range would promise nine too many.

This extends an earlier formula valid up to 4 choices per 15 people. It assumes two-way links and lets the planner see the network before choosing.

We verify the integer budget comparison, the affordable number of replacements and the matching estimate.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
