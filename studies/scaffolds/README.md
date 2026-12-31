# The sharp 45-degree threshold for joining branching print supports

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/scaffolds.pdf) · [Review](review.md) · [Lean](../../formal/Scaffolds.lean)

For a row of 3D print supports, joining branches as high as possible minimizes length for a fixed pairing up to 45° from vertical. Above that, even three supports can benefit from a lower join.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py scaffolds` and `lean formal/Scaffolds.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

A separate search matched all 220 test cases. At four contacts the greedy rule used 60.25 units and the best arrangement used 59. At eight contacts an optimized tree used 47 units, compared with 192 for straight posts.

We minimize length in clear space for contacts in one plane that cannot support each other. Strength and print time need separate tests.

We check the edge-length bound, the two-branch cancellation and the final threshold inequality for rational inputs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
