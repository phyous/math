# Can light from one emission locate the exceptional direction in a collapsing sky?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#snapshot) · [Full paper](../../docs/papers/snapshot.pdf) · [Source](../../studies/snapshot/paper.md) · [Lean](../../formal/Snapshot.lean)

**132 · Relativistic optics · Minor · 9/20** · Research draft awaiting independent review

Under the optical assumptions in the December preprint, contrast grows like the square root of a triple logarithm. We recover the ratio of two angular contraction rates and, when they differ, a preferred axis on the sky. We derive matching worst-case angular precision bounds and quantify the savings from looking again in a smaller region.

## What we found

Yes in the proposed model, even with bounded calibration errors. Compare the inferred lengths of light paths across the sky for one late emission and pick a direction near the minimum. The angular error tends to zero as the emission approaches the singularity.

[OpenAI, Vacuum gravitational collapse I, §9 and Appendix Ao](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Vacuum-gravitational-collapse-I-Failure-of-weak-and-strong-cosmic-censorship-in-vacuum-December-30-2026/paper.pdf)

**Conditional result · Partial check**

Integration of model rays tests the inference step. The application requires the proposed collapse geometry, access to limiting path lengths and relative accuracy. This result relies on a premise we have not established. Its Advance score is capped at 2/4.

## Why it matters

The earlier test required a history of emissions because the leading power of the length is the same everywhere. One snapshot still contains the missing signal, even without knowing the remaining time on the emitter’s clock.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

The reconstruction reduces the observation history needed in a proposed geometry. It remains conditional on the geometry and ideal limiting measurements. A finite detector has not been tested.

Under the proposed collapse geometry, a single relative sky measurement replaces an integral through the emitter’s history and determines its angular precision despite bounded errors.

## Connection to OpenAI · 31 Dec 2026

The argument combines the proposed vacuum ray dynamics with a quantitative analysis of a nearly neutral orbit, the changing shapes of small sky patches and worst-case observational comparisons.

## Proof and calculations

A competing timelike route keeps every first ray away from a hidden fast approach. The derivative of a quadratic return produces two extra powers in the frequency. Integrating arrival slopes removes only one of them from the measured product.

Direct integration at 42 settings, 24,555 perturbed return samples and 46,020 rotated disk tests challenge the estimates. A separate control loses angular precision when the contraction rates are too far apart.

[Read the argument](../../studies/snapshot/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Six statements verify the quadratic cancellation, inverse displacement step, product telescoping, angular pinching, comparison identity and common-error construction over rational numbers.

* [Snapshot.lean](../../formal/Snapshot.lean) — `derivative_cancellation`, `increment`, `telescope`, `pinched`, `integrated_gap`, `common_report`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The experiment uses ideal limiting affine lengths from many rays of a single emission. It requires relative precision. No finite detector performance, independent proof of the proposed collapse or answer on smooth passage at the exceptional generator is claimed.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
