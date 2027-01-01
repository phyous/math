# Power rates for Bayesian social learning on deterministic networks

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/lessons.pdf) · [Review](review.md) · [Lean](../../formal/Lessons.lean)

Even with limited private evidence, a fixed pattern of who watches whom can make every late person's error probability fall at least as fast as a power of their position in line.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py lessons` and `lean formal/Lessons.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Exact checks cover 1,056 joint report patterns, 1,053 checks on small evidence changes and 255 majority nodes with asymmetric signals.

The construction requires private evidence that can favor either choice. Its exponent is unspecified and its constants may be very large. The constant observation bound uses common signal laws and a particular way to break ties.

Eight theorems check the finite adjustments to evidence in integer units and the number of fixed leaves sufficient to force an outcome in a majority tree.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
