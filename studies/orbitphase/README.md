# Normalized orbit frames for prescribed complex spectra, sharp modal exposure and optimal phase placement

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/orbitphase.pdf) · [Review](review.md) · [Lean](../../formal/Orbitphase.lean)

Two explicit ways of spacing phases make a repeatedly normalized sensor stable at every feasible common sensitivity above one in a broad class of spectra. Independent random angles almost surely fail in the infinite model, even if the sensor is chosen afterward.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py orbitphase` and `lean formal/Orbitphase.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py && uv run --python 3.12 challenge.py
```

Checks 40 exact cumulative cutoffs, 200 prefix inequalities, 126 binary grids, 504 angular sums and nine finite designs against two sets of 100 random trials each.

The classification limits how many modes share a decay scale. The random failure result allows arbitrary rates. Finite comparisons are numerical on a model spectrum with unit-normalized readings and no charge for signal amplification.

Checks the exposure split, row and disk identities, monotone movement of mode weights, and binary reversal on aligned blocks of every size.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
