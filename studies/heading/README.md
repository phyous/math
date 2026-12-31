# Angular information and distinct mixing thresholds for hyperbolic transport

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/heading.pdf) · [Review](review.md) · [Lean](../../formal/Heading.lean)

An imperfect reading of a particle’s direction can reveal where it started. For one deliberate choice of errors, two tests lose that ability at different times, 2.47 and 2.95 times the logarithm of surface area.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py heading` and `lean formal/Heading.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py && python3 windows.py
```

We checked 2,000 reconstructions and simulated 40,000 randomly turning paths per test size. With a progressively more precise heading, 18.96% passed the mathematical test. The limit is 19.04%. Treating the number of turns and the last turn’s timing as independent gave 30.85%.

Ideal motion on negatively curved surfaces. The two numbers belong to one constructed error pattern. The proof without the conjecture applies to the starting regions and surface families detailed in the paper.

Checks the reverse-flight identity, finite weighted kernel and light-cell inequalities, a sum of volume bounds and the precision calculation. The spectral and probability arguments are written out.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. The 31 December revision included review by Claude.
