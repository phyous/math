# Worst-case migration independent of machine count in fully dynamic scheduling on uniformly related machines

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/stepwise.pdf) · [Review](review.md) · [Lean](../../formal/Stepwise.lean)

Yes. Even on machines of very different speeds, a scheduler can stay arbitrarily close to the best current finish time while limiting the work moved on each update to a fixed multiple of that update’s size.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py stepwise` and `lean formal/Stepwise.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Checks 576 updates to the small-job calculation, enumerates 2,016 small placement problems and rounds 48 fractional joins by exact arithmetic. These are component tests.

Existence only. The constants are very large and the proof gives no efficient running time. The machines have fixed speeds and each job must run on one machine.

Five theorems verify that prefix removal keeps each load below its cap and bounds discarded work over arbitrarily many intervals, given the input inequalities.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
