# Can a climate cycle look chaotic for millions of years?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#thaw) · [Full paper](../../docs/papers/thaw.pdf) · [Source](../../studies/thaw/paper.md) · [Lean](../../formal/Thaw.lean)

**09 · Planetary climate dynamics · Significant · 14/20** · Research draft awaiting independent review

The printed model constants give an attracting cycle with three upward crossings of 273 K. Computing two reference values directly gives a four-crossing cycle lasting 20,324.24 years. In the first model the exact test at one starting phase goes from −0.726 to +0.380 per million years as the window grows from five to 25 intervals.

## What we found

At a setting illustrated as chaotic, a model planet can repeat its climate every 15,202.88 years. A test for chaos gives a positive result on this stable cycle even with exact trajectories over 12.5 million years.

[Figure 2 · Langbert, Apai and Malhotra](https://arxiv.org/abs/2607.12972v1)

[Chaos near freezing · Langbert, Apai and Malhotra](https://arxiv.org/abs/2607.12972v1)

**Reanalysis · Exact certificate**

Interval bounds certify attraction near two cycles and a positive finite diagnostic. A second solver checks trajectories. Neither test rules out another attractor or estimates how common chaos is.

## Why it matters

Climate forecasts for other planets depend on whether small changes really grow. Motion along the same cycle can separate two climates during a fast transition.

**Potential impact 14/20** · Research 3/4 · Practice 2/4 · Advance 3/4 · Reach 2/4

Certified attracting cycles produce positive estimates under a reported chaos diagnostic, changing how to test that setting. The certificate is local and leaves coexistence possible.

A certified planetary climate cycle produces the same positive sign used to classify simulated planets as chaotic.

## Connection to the release

A return map measures attraction across the orbit. Its derivative and the separate fixed-time flow derivative answer different questions about predictability.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

## Proof and calculations

Intervals enclose each crossing and show that the full return pulls nearby states together. Separating a small time shift from the remaining displacement lets the calculation follow two trajectories through 25 resets.

The interval replay checks both cycles, phase fractions and the nonlinear experiment. A separate BDF comparison changes the five-interval estimate from about +31.76 to −0.74 by changing tolerances and sharing steps.

[Read the argument](../../studies/thaw/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the section correction, finite displacement scaling, cancellation of consecutive speed ratios and two bounds for repeated transverse contraction.

* [Thaw.lean](../../formal/Thaw.lean) — `sectionProjection`, `resetScale`, `telescope`, `transverseStep`, `phaseBound`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The proof is local, with a specified phase and perturbation direction. Other attractors could coexist. The numerical control uses stated solver choices and cannot identify the cause of the published survey results.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
