# Exact percentile distortion of positional veto cores at fixed candidate counts

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/percentile.pdf) · [Review](review.md) · [Lean](../../formal/Percentile.lean)

For four sites and two approvals per voter, an eligible winner can be five times as far away as the best site at the 75th percentile. At the 80th percentile the worst factor drops to three.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py percentile` and `lean formal/Percentile.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && uv run --python 3.12 challenge.py
```

Exact checks covered 209 score vectors, 555 examples reaching a factor of five, and 22,189 small ballot profiles. The program uses all candidate subsets for matching and shortest paths for distances.

The result uses the full veto core and arbitrary electorate sizes. It permits ties in distance, independent of how voters order tied sites. It makes no prediction about the distances in a particular election.

Checks the first capacity comparison, the pairwise support inequality and its tight masses, and one metric bound. Realization of all ballot types and the complete threshold theorem remain written arguments.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
