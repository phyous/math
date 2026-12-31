# Can two different crystals give the same diffraction rings?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#powder) · [Full paper](../../docs/papers/powder.pdf) · [Source](../../studies/powder/paper.md) · [Lean](../../formal/Powder.lean)

**32 · Materials science** · Research draft awaiting independent review

A detector sees rings when waves scatter from tiny crystals pointing in many directions. Changing the spacing between atoms shifts all the rings. Mixing several spacings can make square and triangular arrangements look identical, right down to the brightness of each ring.

## What we found

In our example a square crystal pattern and a triangular one have 13 identical rings. Only one has a 14th ring in the scan. We found exactly how far an ideal scan must go to tell them apart even when the spacing varies.

## Why it matters

A short scan can make a pure sample look like the wrong crystal. The formula gives a benchmark for deciding how much of the pattern a measurement or simulation needs.

## Connection to the release

The exact scan lengths follow from counting rings. A separate estimate for the false peaks left by fitting the wrong crystal depends on a Riemann hypothesis in the release.

**[Riemann hypotheses for two Dirichlet functions](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)**

The sharp measurement ranges and the full-pattern uniqueness proof are unconditional. The upper growth bound for false peaks assumes the degree-one zero statement for the primitive character modulo 4, or modulo 3 when the crystal types are reversed. Those hypotheses predate the release.

[Full source map](../source/APPLICATIONS.md#powder) · [What the statement audit checks](../source/README.md)

## Proof and calculations

Cancel the square pattern one ring at a time. The remaining measurements reconstruct the distribution of spacings by a contraction. Explicit pairs first differ exactly at each proposed boundary. For arbitrary ranges an older theorem on zeros gives uniqueness with a complete scan.

Direct counts of lattice points reproduce 156 indistinguishable pairs up to the final reading and recover 780 signed mixtures exactly. Two independent methods also agree on the first 50,000 coefficients produced by fitting the wrong lattice.

[Read the argument](../../studies/powder/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the exact first differing ring for all three families of examples, the separation of the final measurement intervals after clearing denominators and a two-observation inversion. The general proof for measures and the analysis of zeros are in the paper.

* [Powder.lean](../../formal/Powder.lean) — `narrow`, `middle`, `wide`, `distinguish`, `fourth`, `descent`, `inverseSamples`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Ideal two-dimensional lattices, a known range of spacings and exact ring intensities with known response corrections. Finite detector resolution, backgrounds and unknown scattering factors can change what is recoverable.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
