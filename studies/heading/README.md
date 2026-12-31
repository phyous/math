# Angular information and distinct mixing thresholds for hyperbolic transport

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/heading.pdf) · [Review](review.md) · [Lean](../../formal/Heading.lean)

An imperfect reading of a particle’s direction can still reveal where it started. For an error pattern built to separate two tests, one settles after 2.47 times the usual wait and the other after 2.95. This assumes a spectral bound not proved for all our surfaces.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py heading` and `lean formal/Heading.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py
```

We checked 2,000 reconstructions and simulated 40,000 randomly turning paths per test size. With a progressively more precise heading, 18.96% passed the mathematical test. The limit is 19.04%. Treating the number of turns and the last turn’s timing as independent gave 30.85%.

Ideal motion on large negatively curved surfaces. For our example family the spectral bound is Selberg’s conjecture, which has been proved up to level 880. The two numbers belong to one designed pattern of angular errors. With random long runs, a sharp transition can disappear altogether.

Checks the reverse-flight identity, finite weighted kernel and light-cell inequalities, a sum of volume bounds and the precision calculation. The spectral and probability arguments are written out.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
