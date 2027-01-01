# Distillation rates of Newtonian two-particle marginals in the semiclassical limit

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/partners.pdf) · [Review](review.md) · [Lean](../../formal/Partners.lean)

For one family of independent starting states, usable entanglement between any two particles grows logarithmically as the quantum scale shrinks. With a third particle present, the growth rate drops to one third. With four, the pair approaches a separable state. Another preparation preserves growing entanglement among any number of particles.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py partners` and `lean formal/Partners.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py && python3 challenge.py
```

Checks exact tidal matrices, Gaussian partial transposes on six regular trajectories, 36 finite register bounds and solutions of the original bracket equations for 3, 6 and 12 unequal masses.

These are existence results for pure product inputs under ideal Newtonian motion in three dimensions. The many-pair construction can use rare components and many copies. No laboratory noise threshold or universal rate for arbitrary preparations is claimed.

Proves finite register variance, the three-dimensional skew factorization, the spectator bracket and velocity cancellations, and a postselection estimate over rational numbers.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
