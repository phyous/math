# Minimum-duration positive input shaping for paired modes with repeated zeros

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/shaping.pdf) · [Review](review.md) · [Lean](../../formal/Shaping.lean)

We can tell when a known timing limit for a vibration-free command can be reached. If all the required pushes have positive weight, the unique fastest design survives small changes in the vibration frequencies and decay rates.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py shaping` and `lean formal/Shaping.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && uv run --python 3.12 shaping_offgrid.py
```

Four optimal designs checked over continuous intervals, including three with uneven spacing. The script encloses the impulse times and weights and checks the separating function between impulses.

Nonnegative impulses in a linear model. The proof covers paired modes, small deviations from strictly positive designs and the specific detuned examples. Changes to the machine require a fresh design.

Checks the four-harmonic polynomial, both cancellation moments, uniqueness from the folded equations and a positivity identity. The lower bound for continuous delays uses a contour integral in the paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
