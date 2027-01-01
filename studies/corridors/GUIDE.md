# How accurately can we predict long flights through a grid of tiny obstacles?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#corridors) · [Full paper](../../docs/papers/corridors.pdf) · [Source](../../studies/corridors/paper.md) · [Lean](../../formal/Corridors.lean)

**103 · Kinetic theory · Significant · 13/20** · Research draft awaiting independent review

Some particles can travel a very long way by slipping through open lanes in a grid of obstacles. As the obstacles shrink, new lanes open in groups. We found that the resulting jumps can be too large for a proposed smooth prediction, even when that prediction gets the leading term right. The two- and three-dimensional grids a physicist would care about stay undecided. There we settle a one-parameter family of stretched grids, with unidentified exceptions, and not the square or cubic cell. None of this proves the Riemann hypothesis.

## What we found

Dettmann suggested in 2011 that the accuracy of a long-flight formula is tied to the Riemann hypothesis. On a four-dimensional grid they are equivalent. From dimension seven up that accuracy is impossible. In eight, averaging over obstacle sizes restores the link.

**Equivalence · Partial check**

Two independent calculations check leading constants. The sampled shell errors and dimension threshold have negative controls. The RH equivalences and the all-shell proof from dimension seven onward are written arguments. The score covers the reduction. It gives no credit for resolving the open statements.

## Why it matters

As obstacles shrink, whole sets of new paths open at once. We can tell when these jumps overwhelm the signal a simulation is looking for and how averaging can recover it.

**Potential impact 13/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 1/4

Earlier billiards work already connected escape and zeta zeros. The new distinction between dimensions answers part of Dettmann’s question. The ordinary square and cubic cases remain open.



## Connection to the release

The ordinary Riemann hypothesis in the release would give the predicted accuracy in four dimensions and the averaged eight-dimensional model. Our converses and the obstruction in higher dimensions do not assume it.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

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

We analyze the long-flight probability in an ideal periodic model. The order of limits matters. Time goes to infinity at each fixed obstacle size and the size shrinks only afterwards. We leave the unaveraged five- and six-dimensional cases open, and we do not decide the square or cubic cell in two and three dimensions.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
