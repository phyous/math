# How much memory does rainflow fatigue estimation need for individual updates and running totals?

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/rainflow.pdf) · [Review](review.md) · [Lean](../../formal/Rainflow.lean)

To track every change in a wear model within a one-sided 1% tolerance, any deterministic monitor needs at least 920 bits of history at 4,096 stress levels. Just 176 bits suffice for the same guarantee on the running total.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py rainflow` and `lean formal/Rainflow.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 rain_xu.py && python3 rain_increments.py && python3 packing.py && python3 challenge.py
```

The continuation test compares 304,045 pairs of histories over small grids. It also checks 58,504 pairs from the lower bound. Other tests check ordered segment storage, cycle counting and the optimized curve.

We start at the lowest level. The guarantee concerns a range-only fatigue model. The bit count excludes the program, temporary arithmetic and separate totalizer. It does not bound error against physical wear.

Proves that descending tests identify the ordered memory vector for positive integer weights, and checks the chord error identity. The optimal state count and asymptotic analysis use written proofs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
