# An inradius bound for cylindrical capacity and sharp counts for parallel Lagrangian barriers

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/barriers.pdf) · [Review](review.md) · [Lean](../../formal/Barriers.lean)

Yes. With n position coordinates, removing all momenta at a grid of positions lets any bounded region squeeze into an arbitrarily narrow cylinder. The number needed scales as the inverse of the target area raised to the nth power, up to fixed factors.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py barriers` and `lean formal/Barriers.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Checks 12,096 smoothed comparisons, 207,360 exact gradient segments, 311,040 seam cases and carries through 100 digits. An independent construction tests 4,320 perturbations.

The result needs at least two position coordinates. It controls the order of the number of planes. The exact constants remain unknown. The embedding need not extend across any missing position.

Six proofs check the signed digit estimates and the key inequalities separating the turns at a moving corner.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
