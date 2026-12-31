# Price intervals for timely updates over a Markov erasure channel

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/updates.pdf) · [Review](review.md) · [Lean](../../formal/Updates.lean)

A sensor can use a known scheduling rule even when its connection fails in bursts. For a range of transmission prices, a constant wait beats or ties every pattern of positive whole-number waits.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py updates` and `lean formal/Updates.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && uv run --python 3.12 recheck.py && python3 changes.py && python3 updates_priority.py && uv run --python 3.12 updates_blocks.py
```

An independent calculation recovered the same average and both price endpoints in 2,130 cases. The four examples with positive correlation are computed directly one slot at a time.

A stationary two-state channel, no feedback and periodic schedules. The certificate for all integer waits assumes nonnegative correlation. A deadline can favor a different schedule.

Verifies the finite-list identity for accumulated age, a residual square and inequality, and the rational identities for the displayed schedule and the order-independent channel. The infinite series and optimization proofs are in the paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
