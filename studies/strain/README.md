# Selective strain divergence and the sharp rearrangement threshold for two material corrections

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/strain.pdf) · [Review](review.md) · [Lean](../../formal/Strain.lean)

One small force, smooth except at a single final point, keeps the Newtonian velocity gradient small and continuous yet makes the strain diverge there under both corrections, for every positive material time up to a prescribed ceiling.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py strain` and `lean formal/Strain.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py && python3 challenge.py
```

Two calculations compare the signed and squared pulse responses in 18 cases. A separate exact calculation tracks the strain estimate across 528 boxes with uneven force allowances.

The force acts at arbitrarily short scales. Singularity under everywhere smooth forcing or in unforced flow remains open. The growth laws are specific to the constructed inputs.

Ten statements include escape of the scalar sequence with bounded cumulative error, a discrete clock inequality and transfer of weighted square bounds across geometric scales. The evolution estimates remain on paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
