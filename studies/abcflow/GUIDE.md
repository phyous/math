# When does a localized ABC flow stay smooth?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#abcflow) · [Full paper](../../docs/papers/abcflow.pdf) · [Source](../../studies/abcflow/paper.md) · [Lean](../../formal/Abcflow.lean)

**27 · Fluid dynamics · Significant · 14/20** · Research draft awaiting independent review

The effective amplitude is the multiplier times the square root of the spread of the squared coefficients, divided by viscosity. Small effective amplitude guarantees regularity. At one viscosity a value of 90 suffices to approximate any prescribed smooth target of the stated class, however large. A thin-shell launch with one sign of spin can reverse nearly all its remaining signed helicity fraction.

## What we found

If the three wave strengths have equal magnitudes, spreading any fixed smooth envelope far enough gives a globally regular flow. With unequal strengths, one positive envelope can instead prepare an arbitrary continuous family of velocities across a viscosity interval.

[OpenAI · Navier–Stokes V, Lemma 3.1 and §§3–4](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-V-Returning-profiles-and-control-across-viscosities-December-28-2026/paper.pdf)

**Written proof · Partial check**

Exact Fourier sums check the limiting response. Global regularity for balanced strengths relies on the analytic localization argument and a sufficiently spread envelope.

## Why it matters

A periodic ABC wave by itself simply fades. Localizing it makes its total energy finite and can drive an entirely new flow after the original wave disappears.

**Potential impact 14/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 2/4

Settles the balanced case of a stated localization problem and gives a way to prescribe entire viscosity responses with one positive envelope. The construction can require extremely large distances, and singularity formation is conditional.

The result answers the balanced case of a stated open localization problem and shows why a uniform extension to unequal coefficients would exclude robust singular behavior.

## Connection to OpenAI · 31 Dec 2026

The independent phases of OpenAI’s Paper V help answer a localization question of Ciampa and Lucà. Pressure removes the isotropic part. A two-dimensional logarithmic cutoff restores positivity.

## Proof and calculations

Following the fast wave through its decay reveals a tensor made from the three squared wave strengths. Its unequal entries permit a sequence of transfers from a single positive scalar. Recursive amplitude bounds prevent the required multiplier from growing with target size.

Exact Fourier sums check the limiting sign and magnitude for two periodic examples. Other checks cover 64 extreme tensors, 153 polarization calculations and 2,560 schedules of powers.

[Read the argument](../../studies/abcflow/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Eight component lemmas verify the polarization gain, tensor reconstruction, signed powers and scalar cost estimates.

* [Abcflow.lean](../../formal/Abcflow.lean) — `frameMoments`, `frameAssembly`, `signedKick`, `powers`, `rootGap`, `meanBound`, `diagonalCost`, `lastScalar`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The scale is identified up to constants. Required envelopes may have many oscillations and very large extent. Inferring singular launches requires an open set of singular solutions, an external hypothesis not verified here.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
