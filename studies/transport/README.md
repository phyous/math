# Necessary scales for regularization by projected transport noise under stable Navier–Stokes collapse

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/transport.pdf) · [Review](review.md) · [Lean](../../formal/Transport.lean)

Conditional on a reported stable deterministic singularity, every fixed finite set of random shear currents fails with probability approaching one on a sequence of smooth flows whose critical norm stays bounded.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py transport` and `lean formal/Transport.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Exact fractions check 4,116 ordered frequency shifts and 1,026 shear projection cases. Two formulas for Brownian exit agree at 26 deformation scales.

The deterministic stability property from OpenAI's Paper V remains an unverified input. The analysis concerns strong solutions on a periodic box. The bound is necessary and may be far from sufficient.

Seven proofs check the Itô correction, projection geometry, second-level cancellation and steps of the deformation, pressure and time budgets.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
