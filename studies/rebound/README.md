# Semiclassical transport through isolated binary collisions and a sharp planar criterion for inverse powers

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/rebound.pdf) · [Review](review.md) · [Lean](../../formal/Rebound.lean)

When just two gravitating bodies meet, their relative momentum runs beyond every fixed bound at the collision. Afterward the probability follows the classical continuation in which the pair emerges along its incoming ray. This remains true when the other bodies move.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py rebound` and `lean formal/Rebound.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && uv run --python 3.12 challenge.py
```

Checks 140 polynomial Laplacians, 108 exact operator products, 32 Fourier comparisons and 12 nearly radial return orbits.

Other bodies must remain separated during each isolated encounter. The result assumes a particular quantum energy form, excludes triple collisions and gives no angular distribution at the instant of divergent momentum. An optional later escape conclusion uses a recent preprint.

Verifies rational identities for the two coordinate maps, their differential metrics and a general elimination argument for the endpoint expansion.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
