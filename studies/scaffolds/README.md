# The sharp 45-degree threshold for joining branching print supports

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/scaffolds.pdf) · [Review](review.md) · [Lean](../../formal/Scaffolds.lean)

For 3D print supports in one straight row, with the order of merging fixed, joining as high as possible is shortest up to 45° from vertical. Above 45° even three supports can do better with a lower join. Outside a single row the rule can fail at any angle.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py scaffolds` and `lean formal/Scaffolds.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

A separate search matched all 220 test cases. At four contacts the greedy rule used 60.25 units and the best arrangement used 59. At eight contacts an optimized tree used 47 units, compared with 192 for straight posts.

We minimize length in clear space for contacts in one vertical plane that cannot support each other. That single row matters. If one of three contacts at equal height sits slightly out of line, a lower join can be shorter at every angle, although the saving may be tiny. Strength and print time need separate tests.

We check the edge-length bound, the two-branch cancellation and the final threshold inequality for rational inputs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
