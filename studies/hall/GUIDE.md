# How big a blank spot can a magnetic sweep leave?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#hall) · [Full paper](../../docs/papers/hall.pdf) · [Source](../../studies/hall/paper.md) · [Lean](../../formal/Hall.lean)

**159 · Quantum Hall physics · Minor · 9/20** · Research draft awaiting independent review

A magnetic field changes which states an electron can occupy in a crystal model. We plot each allowed field setting against a number describing the Hall response in the first energy gap. Even a map with hundreds of thousands of points has surprisingly large holes. Adding a sparse diagonal of points changes the size of the largest one. The scale of the holes and their shape come from Blomer, Risager and Shparlinski in 2024. What is new here is a counting law that holds uniformly around any center at the critical scale, and the two exact constants it gives. Fujii and Kitaoka studied the covering question for a single prime cell size in 1997, and Erdős problem 445 is a close relative.

## What we found

Plotting magnetic fields against Hall labels leaves blank spots. Blomer, Risager and Shparlinski found how they scale. We find the constant. For large cell sizes up to Q the biggest blank disk has radius about 0.775/√Q, or 0.877/√Q with only sizes from Q/2 to Q.

**Equivalence · Partial check**

A short label list tests the assignment and finite bounds. The arithmetic equivalence is for a specified smoothed density, leaving the underlying hypothesis open. The score covers the reduction. It gives no credit for resolving the open statements.

## Why it matters

This tells simulation designers how large a magnetic cell they need to cover the label map at a target resolution. Counting how many samples they have can give a misleading answer.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

A uniform local law fixes two sharp constants for gaps in the flux-label map beyond the known scale. These gaps measure label coverage, with no prediction of observable energy widths.

The exact gap measures coverage by rational labels for a specific grid model. It does not determine the widths of physical energy gaps.

## Connection to the release

The two coverage constants are unconditional. A separate prediction for how fast a specific sampling pattern becomes uniform is equivalent to the ordinary Riemann hypothesis.

**[The ordinary Riemann hypothesis](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)**

The sharp error estimate for the limiting density under a specified smooth weight is equivalent to the ordinary Riemann hypothesis. The covering constants and the local profile formula do not require that hypothesis.

[Full source map](../source/APPLICATIONS.md#hall) · [What the statement audit checks](../source/README.md)

## Proof and calculations

We enlarge a window around a possible hole, count the labels by a change of integer coordinates and show that the largest hole must form near one particular corner. The nearest diagonal and a curved boundary determine its size.

We calculated 40 Hall labels directly from the quantum states and certified six bounds by covering the whole map in small squares. With cell sizes through 1,024 the scaled radius lies between 0.778921 and 0.780782. Its limit is about 0.774962. With only sizes from 512 to 1,024 it is still about 1.7 percent below its limit. The computation is a consistency check. The constants come from the proof.

[Read the argument](../../studies/hall/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the integer coordinate identity and polynomial certificates behind the two covering constants. The uniform counting estimate, geometry and Mellin argument are written proofs.

* [Hall.lean](../../formal/Hall.lean) — `chart`, `hyperbola`, `diagonal`, `tip`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The map uses rational flux, the rectangular nearest-neighbor model and the first Hall gap label divided by cell size modulo one. The result measures label coverage. It does not predict the energy width or detectability of a gap.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
