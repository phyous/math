# Can two different crystals give the same diffraction rings?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#powder) · [Full paper](../../docs/papers/powder.pdf) · [Source](../../studies/powder/paper.md) · [Lean](../../formal/Powder.lean)

**172 · Materials science · Minor · 9/20** · Research draft awaiting independent review

A detector sees rings when waves scatter from tiny crystals pointing in many directions. Changing the spacing between atoms shifts all the rings. Mixing several spacings can make square and triangular arrangements look identical, right down to the brightness of each ring.

## What we found

For our ideal model of varying crystal spacings, two samples can have 13 identical rings. The fourteenth distinguishes them if its exact position is recorded. If the detector loses sensitivity at the edge, it can miss that difference.

[Baake, Frettlöh and Grimm · Eq. 5](https://arxiv.org/abs/math-ph/0610012)

**Conditional extension · Exact certificate**

Enumerated pairs certify coincidences in the stated model. The exact separation for the selected range survives without the conditional large-scale estimate. Only the result that survives without the extra hypothesis contributes to the score.

## Why it matters

A scan ending exactly on a needed peak can identify a pattern in the ideal calculation yet fail with a small position error. The paper quantifies the benefit of extending one such scan by 1.25%.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

An exact cutoff tells when mixed-scale square and triangular diffraction become distinguishable. The finite rule covers a specified two-dimensional model over a squared-radius ratio below 2.5.

This is a scale-mixture question posed for an ideal model. The finite scan threshold is proved for a spacing range parameter below 5/2. The all-scales result applies a theorem of Bombieri and Perelli.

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

The sharp finite scan formula assumes exact intensities and a ratio below 2.5 between the largest and smallest possible first squared radii. A separate noise result uses a specific error model. No test on a laboratory instrument.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
