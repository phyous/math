# Can a stable climate cycle give a positive test for chaos?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#thaw) · [Full paper](../../docs/papers/thaw.pdf) · [Source](../../studies/thaw/paper.md) · [Lean](../../formal/Thaw.lean)

**131 · Planetary climate dynamics · Minor · 9/20** · Research draft awaiting independent review

The cycle’s long-run exponent is zero. Near one chosen phase and direction, a finite shift gives −0.726 per million years after five resets and +0.380 after 25. Evaluating two rounded constants from their definitions gives a second cycle of 20,324.24 years in the modified model.

## What we found

With the constants printed in the paper, a model climate repeats every 15,202.88 years. At a phase and direction we chose, the exact test gives +0.380 per million years after 25 resets. That is about 1% of the largest survey values.

[Four-feedback climate model · Langbert, Apai and Malhotra](https://arxiv.org/abs/2607.12972v1)

**Reanalysis · Exact certificate**

We certify a cycle with the printed constants and check one finite experiment in a small neighborhood. The orbit does not reproduce the trajectory in Figure 2.

## Why it matters

A test can register growth when two points on the same cycle enter a fast transition at different times. The certified orbit gives a way to check the test against a known long-run result.

**Potential impact 9/20** · Research 2/4 · Practice 2/4 · Advance 2/4 · Reach 1/4

The cycle gives a benchmark for testing a chaos diagnostic. Finite positive values on regular orbits were known. The new bounds cover a chosen phase and direction in one model and cannot explain the survey’s largest values.

Niu previously reported small positive estimates on regular orbits. This study gives rigorous bounds for a specific planetary model and a reproducible numerical test.

## Connection to the release

A return map measures attraction across the orbit. Its derivative and the separate fixed-time flow derivative answer different questions about predictability.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

## Proof and calculations

Intervals enclose each crossing and show that the full return pulls nearby states together. Separating a small time shift from the remaining displacement lets the calculation follow two trajectories through 25 resets.

For an infinitesimal shift along the cycle, the estimate after 25 resets is positive for about 62% of starting phases. Interval bounds check the orbit, extrema and finite experiment separately. A numerical control varies solver tolerances and step sharing.

[Read the argument](../../studies/thaw/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the section correction, finite displacement scaling, cancellation of consecutive speed ratios and two bounds for repeated transverse contraction.

* [Thaw.lean](../../formal/Thaw.lean) — `sectionProjection`, `resetScale`, `telescope`, `transverseStep`, `phaseBound`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Our certified orbit does not match the 275 K trajectory in Figure 2. The proof covers one printed parameter setting and a rounded-constant comparison. It leaves other attractors possible and says nothing about how common chaos is in the survey.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
