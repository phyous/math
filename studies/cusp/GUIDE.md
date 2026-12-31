# Where does a new pattern appear first?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#cusp) · [Full paper](../../docs/papers/cusp.pdf) · [Source](../../studies/cusp/paper.md) · [Lean](../../formal/Cusp.lean)

**44 · Phase transitions on curved surfaces** · Research draft awaiting independent review

Picture two funnels joined at the wide end. Put a rule on the surface that forces opposite points to have opposite signs. Just past the threshold for a pattern to form, almost nothing changes in the middle. A strong pattern appears far out in each funnel. Move closer to the threshold and those patches slide even farther away.

## What we found

On a curved surface with two long, narrowing ends, a new pattern first becomes strong near the tips. We found how far out to look and how much energy it saves. Two number theory claims would extend the result to a whole family.

## Why it matters

A simulation that cuts off the tips too early can miss the transition altogether. Our formula says how far the model must extend and predicts which tips take opposite signs.

## Connection to the release

The Selberg bound rules out waves below the transition. A separate correspondence with finite representations rules out a wave exactly at it. Together they predict the exponential law throughout this family.

**[The Selberg bound and the eigenvalue ¼ correspondence](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37647-L37648)**

The family-wide law is equivalent to excluding cusp waves at or below the spectral edge at squarefree levels. We use two separate classical readings of the release. One excludes lower eigenvalues. The second must preserve the determinant and conductor to exclude equality.

[Full source map](../source/APPLICATIONS.md#cusp) · [What the statement audit checks](../source/README.md)

## Proof and calculations

We cut the surface at increasing heights and estimate the energy on either side. Matching the limiting profiles to waves reflected by the center fixes both the energy coefficient and which ends take opposite signs. A separate argument settles the two-ended example.

We checked the reflected waves by two methods at five levels and six numerical runs of the transition profile. For the simplest surface, the predicted energy gain divided by its exponential scale approaches 0.131921. The calculation checks the ingredients of this limit.

[Read the argument](../../studies/cusp/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the rational tail estimate, amplitude optimization identity, fourth-power cancellation and sign swap. The spectral estimates, compactness and front selection are on paper.

* [Cusp.lean](../../formal/Cusp.lean) — `tailCost`, `bestGain`, `sineFourth`, `swap`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

This is a mathematical model of a scalar field with a prescribed symmetry. The two-ended level-two example is unconditional. The prediction at every squarefree level needs a strict spectral bound. The limit is taken at fixed level.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
