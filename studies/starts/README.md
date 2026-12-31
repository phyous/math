# Tight capped-query complexity for a bounded run from a designated state

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/starts.pdf) · [Review](review.md) · [Lean](../../formal/Starts.lean)

Yes. In a hidden branching system, deciding whether any command sequence keeps one starting item’s descendants bounded takes as many experiments, up to constant factors, as learning every finite population count.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py starts` and `lean formal/Starts.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Searches 73,490 reachable support configurations across 776 systems, checks 8,144 mixed traces, and enumerates adaptive transcripts from 28,561 hidden tables. Also tests recovery on two-type systems.

The maximum number of children is fixed and at least two. The decision concerns one specified type. The corresponding question about agreement of all schedules at every start remains open for intermediate caps.

Six proofs check uniqueness of the pooled target, the mixed trace formula and cancellation, conditional probability bounds, a characteristic-function identity and a local variation inequality.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
