# The sharp Bond-albedo ambiguity of full spectral phase curves in local radiative equilibrium

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/albedo.pdf) · [Review](review.md) · [Lean](../../formal/Albedo.lean)

Two model planets can look identical from Earth over a full orbit, even across the entire heat spectrum, yet absorb different shares of their sunlight. We narrowed the largest possible gap to between 12.991 and 12.998 percentage points.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py albedo` and `lean formal/Albedo.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

All 40,320 permutations of eight latitude ranks reproduce the small-grid optimum. Exact bounds enclose the continuous optimum. A second pair that reflects between 10% and 90% locally still differs by more than nine percentage points.

An edge-on, tidally locked sphere with diffuse reflection, local blackbody reradiation and a dark nightside. The number is a worst-case gap across maps. Eclipses and atmospheric heat transport are excluded.

Checks the rational heat constraint and the algebra of the rank swap, energy change and bounded-albedo cost. The spectrum argument, extremal proof and numerical enclosure are separate.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
