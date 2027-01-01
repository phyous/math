# The sharp asymptotic sufficient load for nonpreemptive open shops

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/workload.pdf) · [Review](review.md) · [Lean](../../formal/Workload.lean)

In a nonpreemptive open shop, each job visits every machine in any order. If the busiest machine has more than twice the machine count times the longest operation in work, by any fixed percentage, its load alone sets the finish time for all sufficiently large machine counts.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py workload` and `lean formal/Workload.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py && python3 stress.py
```

Exact checks cover 561 grid averages, 39,270 grids with gaps and a small matching experiment. A separate finite search replays 15 schedules with 12,960 operations and 150 exchanges.

No explicit machine cutoff or exact finite threshold. The randomized algorithm has expected polynomial time for rational inputs in the stated regime, with potentially very large constants.

Seven theorems count the permitted exchanges given the density bounds and check that a chosen exchange adds exactly the missing operation and position to the matching.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
