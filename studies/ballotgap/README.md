# Full rankings strictly improve randomized percentile distortion over weighted tournament rules

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/ballotgap.pdf) · [Review](review.md) · [Lean](../../formal/Ballotgap.lean)

For travel at the 66th percentile, a lottery using complete ballots can guarantee less than 3.994 times the best possible distance. Any rule using only head-to-head counts faces a worst-case factor of at least four.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py ballotgap` and `lean formal/Ballotgap.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && uv run --python 3.12 challenge.py
```

An exact solver checked 4,427 games and 264,541 choices of rival and nearby voters. The triangle estimate passed 118,098 weighted graphs. The pairwise lower examples were reconstructed at 9, 27 and 81 sites.

The exact optimum is open. The guarantee concerns the expected percentile distance of the winning site in a common metric. It makes no prediction about a typical election.

Checks four inequalities for weighted arcs, missing triangles, the second moment and the final positive gap. The graph construction, ballot arguments and game interpretation remain written proofs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
