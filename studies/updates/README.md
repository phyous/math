# Price intervals for timely updates over a Markov erasure channel

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/updates.pdf) · [Review](review.md) · [Lean](../../formal/Updates.lean)

In a model of a flaky radio link, changing only the order of a sensor’s waits cut the average age of the receiver’s information from 2.78 seconds to 1.28. We calculated when this schedule is optimal.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py updates` and `lean formal/Updates.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && uv run --python 3.12 recheck.py
```

We checked 4,016 schedules with two wait lengths and made 49,128 comparisons allowing other waits. We found a counterexample for strict deadlines. The best average can still mean more readings that arrive too late.

The example uses a link that changes between working and failing with 90% probability per second. The full price formula allows two waiting times. A separate guarantee for constant periods permits all waits under nonnegative correlation. A deadline can favor a different order.

Verifies the finite-list identity for accumulated age, a residual square and inequality, and the rational identities for the displayed schedule and the order-independent channel. The infinite series and optimization proofs are in the paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
