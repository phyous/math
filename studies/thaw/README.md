# Attracting periodic orbits and false positive Lyapunov estimates in a four-feedback planetary climate model

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/thaw.pdf) · [Review](review.md) · [Lean](../../formal/Thaw.lean)

At a setting illustrated as chaotic, a model planet can repeat its climate every 15,202.88 years. A test for chaos gives a positive result on this stable cycle even with exact trajectories over 12.5 million years.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py thaw` and `lean formal/Thaw.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py && uv run --python 3.12 challenge.py && uv run --python 3.12 check.py --bdf
```

The interval replay checks both cycles, phase fractions and the nonlinear experiment. A separate BDF comparison changes the five-interval estimate from about +31.76 to −0.74 by changing tolerances and sharing steps.

The proof is local, with a specified phase and perturbation direction. Other attractors could coexist. The numerical control uses stated solver choices and cannot identify the cause of the published survey results.

Checks the section correction, finite displacement scaling, cancellation of consecutive speed ratios and two bounds for repeated transverse contraction.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
