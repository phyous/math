# A sharp compactness comparison on stable stellar branches and the loss of the mass constraint across branches

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/radii.pdf) · [Review](review.md) · [Lean](../../formal/Radii.lean)

For a star of 1.4 solar masses that shares a stable sequence with a star of 2 solar masses, the sharp minimum radius is about 8.09 km. If the two stars can occupy different stable branches of the same equation of state, the limit falls to 5.84 km. In that case even a much heavier star gives no extra radius constraint.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py radii` and `lean formal/Radii.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py && uv run --python 3.12 challenge.py
```

Interval arithmetic certifies the comparison on 31,997 boxes and brackets the two radius limits. Separate numerical integration checks the variation equations and four two-branch examples.

These are mathematical limits for spherical nonrotating perfect fluids with no imposed crust or nuclear density scale. The example uses an extreme density contrast. Perturbations follow the equilibrium pressure law, with rapid conversion at any internal jumps.

Checks the determinant cancellations, slope and comparison identities, pressure conversion and an algebraic implication of radial stability.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
