# Arbitrary Tolman lengths at fixed bulk and planar free energies and a sharp test of a fluctuation closure

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/tolman.pdf) · [Review](review.md) · [Lean](../../formal/Tolman.lean)

Even liquids with the same bulk equation of state and the same energy for every flat interface can have opposite changes in surface tension when a drop curves. In the models here the leading change can have any magnitude.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py tolman` and `lean formal/Tolman.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py && uv run --python 3.12 challenge.py && uv run --python 3.12 volume.py
```

Eighteen spherical solutions give the predicted signs and magnitudes by two radius and energy tests. An independent square-gradient example checks 61 exact moments and 30 equilibrium solves.

The exact theorem concerns continuum energies and stationary droplets. The water calculation tests the diagnostic with stated pressure continuations. It does not determine the true value for water or invalidate the bulk fluctuation measurements.

Checks the algebra of the planar lower bound, stress divergence, spherical reduction, second-order balance, dividing surfaces and tolerance interval.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
