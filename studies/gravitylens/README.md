# Sharp acceleration budgets and global identifiability from one plane in the interacting Newtonian problem

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/gravitylens.pdf) · [Review](review.md) · [Lean](../../formal/Gravitylens.lean)

Yes, up to turning the whole system over. For n interacting bodies in a generic state, n + 1 real readings of how the tidal pattern accelerates complete the reconstruction. One fewer can leave at least 2ⁿ⁻¹ distinct systems, even with every lower-order reading.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py gravitylens` and `lean formal/Gravitylens.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && uv run --python 3.12 challenge.py
```

Certifies seven false four-body fits by interval arithmetic and a fixed-point argument, separates each by the fifth reading, verifies 42 exact differential ranks and recomputes the quartic determinant from the pair forces.

This assumes a known number of positive point masses, Newtonian isolation and noiseless readings at one instant. A simultaneous mirror reflection and relabeling remain invisible. High-speed alternatives can have nearly indistinguishable normalized readings. No instrument performance is inferred.

Checks the scale inequality and rank arithmetic, and gives two polynomial certificates over commutative rings excluding common projective roots in the characteristic-zero configuration test.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
