# Can more reservoirs replace a second channel for steady heat flow?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#heatmodes) · [Full paper](../../docs/papers/heatmodes.pdf) · [Source](../../studies/heatmodes/paper.md) · [Lean](../../formal/Heatmodes.lean)

**105 · Mesoscopic thermodynamics · Significant · 13/20** · Research draft awaiting independent review

With four or more reservoirs, approaching the earlier fixed-size bound requires a rational return fraction whose reduced denominator fits the number of channels at the measured lead. Three reservoirs admit a one-channel splitter at any intermediate return fraction.

## What we found

A single electronic channel puts a stricter limit on how quietly heat can flow. When reverse transmission must be at least half the forward value at the measured lead, the uncertainty ratio cannot drop below 0.73794. Two channels and five reservoirs can reach about 0.72606.

[Source comparison · heat fluctuations](https://arxiv.org/abs/2612.07836)

**Written proof · Exact certificate**

Rational inequalities enclose the single-channel limits in the half-return example. The exclusion uses an ideal elastic, noninteracting transport model.

## Why it matters

The earlier bound allowed any number of channels, while simulations used one per lead. The distinction matters even with unlimited extra reservoirs. Lower uncertainty means steadier heat flow at the same entropy cost relative to the squared current.

**Potential impact 13/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 1/4

At half reverse transmission, a single electronic channel cannot approach a proposed noise limit even with extra reservoirs. This changes how simulations can test that limit. The model allows vanishing heat flow.

The exact equality test uses ideal elastic transport and a fixed reservoir count. In the limiting comparison at half return the gap between one and two channels is about 0.012.

## Connection to the release

Flow decomposition constrains possible paths. Matrix compression retains the phase constraints on the scattering amplitudes. Bernstein polynomials certify the optimized constants.

## Proof and calculations

Near the earlier limit, the transmission probabilities must follow a single cycle and a swap. Orthogonal quantum amplitudes then require integer mode counts. A three-dimensional compression of matrix relative entropy gives the sharp penalty with only one measured mode.

Exact rational bounds certify both global limits at a return fraction of one half and the five-reservoir example. Direct calculations test 480 random unitary scattering matrices.

[Read the argument](../../studies/heatmodes/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the endpoint comparison, the shot and thermal noise identity, the shifted matrix spectrum and algebra behind two scalar bounds.

* [Heatmodes.lean](../../formal/Heatmodes.lean) — `endpoint_comparison`, `one_mode_noise`, `shifted_spectrum`, `split_slack`, `double_angle`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The bound concerns stationary, elastic and noninteracting electrons. The reported limits allow narrow filters and heat currents tending to zero. They do not guarantee a prescribed cooling rate.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
