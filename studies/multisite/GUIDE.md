# Can a fluid break down at several places at once?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#multisite) · [Full paper](../../docs/papers/multisite.pdf) · [Source](../../studies/multisite/paper.md) · [Lean](../../formal/Multisite.lean)

**136 · Singularity formation · Minor · 9/20** · Research draft awaiting independent review

Each additional nondecaying direction outside the changes of time, place and pose contributes a further condition. The proof constructs families attaining the count. The single-site setting map and the method for choosing events at different amplitudes come from Paper V.

## What we found

Suppose the proposed stable flow patterns exist with the stated properties. To track them at a common first singularity time, the initial flow must meet one independent condition for each extra site. The patterns can run on different clocks.

[OpenAI, Robust blowup in unforced 3D Navier–Stokes V, §§1 and 7](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-V-Returning-profiles-and-control-across-viscosities-December-28-2026/paper.pdf)

**Conditional result · Partial check**

The number of constraints depends on the proposed single-site profile and its stability properties. The tested transfer systems alone do not establish a singular flow. This result relies on a premise we have not established. Its Advance score is capped at 2/4.

## Why it matters

Constructing one carefully chosen flow leaves open how exceptional it is. Counting the independent conditions tells researchers which coincidences could persist when the initial velocity changes.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

The argument counts synchronization constraints under substantial hypotheses on the single-site dynamics. It gives a way to compare candidate profiles. No actual simultaneous singularity follows without those inputs.

The result gives exact dimension and control of simultaneous singular events conditional on single-profile inputs. It leaves existence and other forms of blowup open.

## Connection to OpenAI · 31 Dec 2026

The single-site spectral split in OpenAI’s Paper V supplies the hypotheses. The new step is to recover independent settings at separated sites and count all initial flows in the specified tracking class.

## Proof and calculations

Move the coordinates with the centers, estimate interactions including pressure and solve the decaying directions forward and the other directions backward. Only one choice of time is shared by all sites.

Compares two exact solutions of 45 finite transfer problems and checks 240 changes of variables. A further 216 heat-flow probes test a possible flaw in the continuity argument.

[Read the argument](../../studies/multisite/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Nine statements check projection and perturbation estimates, elimination of the setting variables and the count with any number of fixed coordinates. The infinite-dimensional analysis is in the paper.

* [Multisite.lean](../../formal/Multisite.lean) — `correctedReader`, `projection`, `blockEstimate`, `noKernel`, `settingRank`, `residualOnto`, `freelyMove`, `count`, `fixedCoordinates`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Conditional on the individual profiles and spectral hypotheses. We do not establish singularities for Navier–Stokes. The count is for exponential tracking in a global rescaled norm. It does not classify all singular flows.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
