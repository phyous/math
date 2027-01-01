# How close to a curl eigenfield keeps a flow smooth?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#defect) · [Full paper](../../docs/papers/defect.pdf) · [Source](../../studies/defect/paper.md) · [Lean](../../formal/Defect.lean)

**32 · Fluid dynamics · Significant · 14/20** · Research draft awaiting independent review

Two nearly equal frequencies can leave a slow shear after the initial waves fade. Repeating the construction backwards keeps the initial norm bounded even when the later velocity at time one is arbitrarily large. The result also gives a counterexample to the quantitative estimate in Du and Zhou's preprint.

## What we found

A large periodic velocity stays smooth if its curl error in the specified norm is small enough compared with the inverse frequency. Allow any asymptotically larger error and a fixed ball of initial data can reproduce any smooth mean-zero incompressible velocity to arbitrary accuracy.

[OpenAI, Navier–Stokes V, §§3–4 on preparing a target flow](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-V-Returning-profiles-and-control-across-viscosities-December-28-2026/paper.pdf)

**Conditional extension · Partial check**

Stress identities test the construction. The sufficient regularity estimate and short-time preparation stand separately. Transfer of a singularity needs a stable target that actually becomes singular. Only the result that survives without the extra hypothesis contributes to the score.

## Why it matters

An exact curl eigenfield decays by diffusion alone. Measuring how far that conclusion extends tests a proposed route to regularity for large three-dimensional flows.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

A curl-error bound gives regularity. Outside that scale the preparation result shows how an apparently small defect can have a large effect. This does not give a blowup threshold.

The result identifies an error scale that separates a uniform regularity guarantee from unrestricted growth and trajectory approximation, with a conditional implication for singularities.

## Connection to OpenAI · 31 Dec 2026

Paper V uses waves to prepare flows on the whole space. On a periodic domain, keeping all waves close in frequency gives control of the curl error. The global growth examples use no blowup assumption.

## Proof and calculations

A weighted integral bound controls arbitrary off-band errors at the sufficient scale. At larger allowances, the first nonlinear correction of selected high waves survives diffusion. A square-root reduction in launch cost makes the construction uniform over targets.

Rational arithmetic reconstructs 729 stresses exactly. A separate horizontal-vorticity calculation tests eight carrier frequencies and two resolutions. The surviving unit shear reaches 0.999696 at frequency 1,280.

[Read the argument](../../studies/defect/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Six algebraic lemmas check the eigenvalue difference, projected pair, positive stress decomposition and cost recurrence.

* [Defect.lean](../../formal/Defect.lean) — `difference`, `conjugatePairs`, `projectedStress`, `frameChannels`, `framePositive`, `recurrence`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The global examples and the failed estimate require no singularity hypothesis. Actual blowup at the larger allowance is conditional on a returning profile and torus estimates that were not verified here. The journal version of the tested preprint was not checked.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
