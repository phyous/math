# The sharp cost of missed calls in finite-time pairwise averaging

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/averaging.pdf) · [Review](review.md) · [Lean](../../formal/Averaging.lean)

People average their numbers in pairs. A missed call changes nothing and nobody is told. With 1,024 people an exact average needs ten rounds (Shi and coauthors, 2016). Tolerating one missed pair takes twenty. If a failure skips a whole round, eleven suffice.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py averaging` and `lean formal/Averaging.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

Of 1,679,616 eight-call schedules on four people, 888 give the exact average even after any one call is skipped. We tested the splitting rule on every one and checked larger protocols against one and two losses.

Every pair may meet in the numerical example. Schedules are fixed, each participant keeps a single value, and a missed call changes neither value. Retries and approximate answers are outside the model.

Proves the arbitrary-length deletion bound from a redundancy condition and derives that condition from a rank-one response over rational coordinates. The round constructions are in the paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
