# Sharp radial limits for separating scale mixtures of square and triangular lattices

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/powder.pdf) · [Review](review.md) · [Lean](../../formal/Powder.lean)

In our example a square crystal pattern and a triangular one have 13 identical rings. Only one has a 14th ring in the scan. We found exactly how far an ideal scan must go to tell them apart even when the spacing varies.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py powder` and `lean formal/Powder.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

Direct counts of lattice points reproduce 156 indistinguishable pairs up to the final reading and recover 780 signed mixtures exactly. Two independent methods also agree on the first 50,000 coefficients produced by fitting the wrong lattice.

Ideal two-dimensional lattices, a known range of spacings and exact ring intensities with known response corrections. Finite detector resolution, backgrounds and unknown scattering factors can change what is recoverable.

Checks the exact first differing ring for all three families of examples, the separation of the final measurement intervals after clearing denominators and a two-observation inversion. The general proof for measures and the analysis of zeros are in the paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
