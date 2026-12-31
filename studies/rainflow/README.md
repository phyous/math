# Exact scalar memory for rainflow fatigue and optimal conservative stress curves

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/rainflow.pdf) · [Review](review.md) · [Lean](../../formal/Rainflow.lean)

A fatigue monitor with 4,096 stress levels needs 4,095 bits of history to track a quadratic wear model exactly. For a fixed convex replacement curve that can overestimate total wear by up to 1%, the minimum is just 176 bits.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py rainflow` and `lean formal/Rainflow.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

The replay checks 255 families of states, compares 78,125 short histories to direct cycle counting and tries every small partition at five tolerances. Longer tests run the packed memory update.

We start at the lowest level. The guarantee concerns a range-only fatigue model. The bit count excludes the program, temporary arithmetic and separate totalizer. It does not bound error against physical wear.

Proves that descending tests identify the ordered memory vector for positive integer weights, and checks the chord error identity. The optimal state count and asymptotic analysis use written proofs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
