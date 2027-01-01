# Finite-time Lyapunov estimates on certified periodic orbits in a planetary climate model

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/thaw.pdf) · [Review](review.md) · [Lean](../../formal/Thaw.lean)

With the constants printed in the paper, a model climate repeats every 15,202.88 years. At a phase and direction we chose, the exact test gives +0.380 per million years after 25 resets. That is about 1% of the largest survey values.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py thaw` and `lean formal/Thaw.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py && uv run --python 3.12 challenge.py && uv run --python 3.12 check.py --bdf
```

For an infinitesimal shift along the cycle, the estimate after 25 resets is positive for about 62% of starting phases. Interval bounds check the orbit, extrema and finite experiment separately. A numerical control varies solver tolerances and step sharing.

Our certified orbit does not match the 275 K trajectory in Figure 2. The proof covers one printed parameter setting and a rounded-constant comparison. It leaves other attractors possible and says nothing about how common chaos is in the survey.

Checks the section correction, finite displacement scaling, cancellation of consecutive speed ratios and two bounds for repeated transverse contraction.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
