# Sharp radial limits for separating scale mixtures of square and triangular lattices

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/powder.pdf) · [Review](review.md) · [Lean](../../formal/Powder.lean)

For our ideal model of varying crystal spacings, two samples can have 13 identical rings. The fourteenth distinguishes them if its exact position is recorded. If the detector loses sensitivity at the edge, it can miss that difference.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py powder` and `lean formal/Powder.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 powder_noise.py
```

Direct counts of lattice points reproduce 156 indistinguishable pairs up to the final reading and recover 780 signed mixtures exactly. Two independent methods also agree on the first 50,000 coefficients produced by fitting the wrong lattice.

The sharp finite scan formula assumes exact intensities and a ratio below 2.5 between the largest and smallest possible first squared radii. A separate noise result uses a specific error model. No test on a laboratory instrument.

Checks the exact first differing ring for all three families of examples, the separation of the final measurement intervals after clearing denominators and a two-observation inversion. The general proof for measures and the analysis of zeros are in the paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
