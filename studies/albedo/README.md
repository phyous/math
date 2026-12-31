# The sharp Bond-albedo ambiguity of full spectral phase curves in local radiative equilibrium

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/albedo.pdf) · [Review](review.md) · [Lean](../../formal/Albedo.lean)

A planet’s reflected light can misstate how much sunlight it absorbs, as Cowan, Fuentes and Haggard showed in 2013. We find the largest possible error in an ideal model, even with the full heat spectrum at every phase. It is just under 13 percentage points.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py albedo` and `lean formal/Albedo.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

All 40,320 permutations of eight latitude ranks reproduce the small-grid optimum. Exact bounds enclose the continuous optimum. A second pair that reflects between 10% and 90% locally still differs by more than nine percentage points.

An edge-on, tidally locked sphere with diffuse reflection, local blackbody reradiation and a dark nightside. The number is a worst-case gap across maps. Eclipses and atmospheric heat transport are excluded.

Checks the rational heat constraint and the algebra of the rank swap, energy change and bounded-albedo cost. The spectrum argument, extremal proof and numerical enclosure are separate.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
