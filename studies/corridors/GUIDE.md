# How accurately can we predict long flights through a grid of tiny obstacles?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#corridors) · [Full paper](../../docs/papers/corridors.pdf) · [Source](../../studies/corridors/paper.md) · [Lean](../../formal/Corridors.lean)

**69 · Kinetic theory** · Research draft awaiting independent review

Some particles can travel a very long way by slipping through open lanes in a grid of obstacles. As the obstacles shrink, new lanes open in groups. We found that the resulting jumps can be too large for a proposed smooth prediction, even when that prediction gets the leading term right.

## What we found

We found a sharp split in a proposed prediction. On a four-dimensional grid the proposed accuracy is equivalent to the Riemann hypothesis. In seven or more dimensions it is impossible. In eight dimensions a small spread of obstacle sizes restores the link.

## Why it matters

As obstacles shrink, whole sets of new paths open at once. We can tell when these jumps overwhelm the signal a simulation is looking for and how averaging can recover it.

## Connection to the release

The ordinary Riemann hypothesis in the release would give the predicted accuracy in four dimensions and the averaged eight-dimensional model. Our converses and the obstruction in higher dimensions do not assume it.

**[The ordinary Riemann hypothesis](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)**

The proposed accuracy for long free flights through a four-dimensional cubic grid holds if and only if the ordinary Riemann hypothesis is true. A similar criterion holds after two averages in eight dimensions. The impossibility for the raw estimate from dimension seven up needs no such assumption.

[Full source map](../source/APPLICATIONS.md#corridors) · [What the statement audit checks](../source/README.md)

## Proof and calculations

Between openings the lane contribution is exactly quadratic in obstacle diameter. Comparing it with the curved prediction rules out the proposed accuracy from dimension seven up. We also show when a transform of the flight probability detects the zeros of the zeta function.

Exact counts of lattice points through squared length 4,096 check the four- and eight-dimensional identities. Direct enumeration checks small cases and a separate calculation tests the effect of averaging over obstacle sizes.

[Read the argument](../../studies/corridors/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the exact third-difference cancellation for any list of open paths and the seven- and eight-dimensional leading-power identities. The Mellin arguments are separate.

* [Corridors.lean](../../formal/Corridors.lean) — `spline`, `dimensionSeven`, `dimensionEight`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

We analyze the long-flight probability in an ideal periodic model, first taking the long-time limit. We leave the unaveraged five- and six-dimensional cases open.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
