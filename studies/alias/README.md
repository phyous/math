# The sample cost of detecting a current on a ring with one or two observation delays

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/alias.pdf) · [Review](review.md) · [Lean](../../formal/Alias.lean)

On an eight-stop ring, a 3-to-1 bias can hide from 60 trillion readings at a fixed interval. In our example, taking half the readings 5.63% farther apart makes 360 million enough to spot the drift.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py alias` and `lean formal/Alias.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

An independent calculation combines two Poisson jump counts. It gives a probability distance of about 2.27 × 10⁻⁸ at the first interval. The second produces a measurable sine average of about 0.001418.

We proved bounds for an ideal homogeneous ring with exact timing, a known rate ceiling and error at most one in three for each hypothesis. The numbers are bounds for one specified example.

Checks the two-phase identity, the last arithmetic steps of the sample bounds and the exact cycle-radius calculation. The statistical proof is separate.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
