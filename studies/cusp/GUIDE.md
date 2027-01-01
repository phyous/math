# Where does a new pattern appear first?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#cusp) · [Full paper](../../docs/papers/cusp.pdf) · [Source](../../studies/cusp/paper.md) · [Lean](../../formal/Cusp.lean)

**140 · Phase transitions on curved surfaces · Minor · 9/20** · Research draft awaiting independent review

Picture two funnels joined at the wide end. Put a rule on the surface that forces opposite points to have opposite signs. Just past the threshold for a pattern to form, almost nothing changes in the middle. A strong pattern appears far out in each funnel. Move closer to the threshold and those patches slide even farther away. Berestycki, Berestycki and Schweinsberg already found this distance in a related problem about branching particles. The energy coefficient and the choice of signs are what we add.

## What we found

On some curved surfaces with long, narrowing ends, a new pattern first becomes strong near the tips. We found how much energy it saves and which tips take opposite signs. We prove this for eight surfaces. Two unproved claims would extend it to a whole family.

**Conditional extension · Partial check**

Selected levels support the end profiles. The general family requires a strict spectral gap. Finite reflection and profile calculations cannot establish that hypothesis. Only the result that survives without the extra hypothesis contributes to the score.

## Why it matters

A simulation that cuts off the tips too early can miss the transition altogether. Our formula says how far the model must extend and predicts which tips take opposite signs.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

The leading energy prefactor and sign choice connect ordering to the scattering spectrum. The result holds at eight modular levels, while its full family needs an unproved strict spectral gap.



## Connection to the release

The Selberg bound rules out waves below the transition. A separate correspondence with finite representations rules out a wave exactly at it. Together they predict the exponential law throughout this family. Eight small levels need neither claim. A theorem of Huxley and Otal covers seven of them and a direct argument covers level two.

**[The Selberg bound and the eigenvalue ¼ correspondence](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37647-L37648)**

The family-wide law is equivalent to excluding cusp waves at or below the spectral edge at squarefree levels. We use two separate classical readings of the release. One excludes lower eigenvalues. The second must preserve the determinant and conductor to exclude equality.

[Full source map](../source/APPLICATIONS.md#cusp) · [What the statement audit checks](../source/README.md)

## Proof and calculations

We cut the surface at increasing heights and estimate the energy on either side. Matching the limiting profiles to waves reflected by the center fixes both the energy coefficient and which ends take opposite signs. A separate argument settles the simplest two-ended example, and a classical theorem settles seven more levels.

We checked the reflected waves by two methods at five levels and six numerical runs of the transition profile. For the simplest surface, the predicted energy gain divided by its exponential scale approaches 0.131921. The calculation checks the ingredients of this limit. At level 6, which has four ends, two sign patterns compete. In direct numerical solutions the predicted pattern gained 6.703 times as much energy as its rival. The predicted limit is 6.705.

[Read the argument](../../studies/cusp/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the rational tail estimate, amplitude optimization identity, fourth-power cancellation and sign swap. The spectral estimates, compactness and front selection are on paper.

* [Cusp.lean](../../formal/Cusp.lean) — `tailCost`, `bestGain`, `sineFourth`, `swap`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

This is a mathematical model of a scalar field with a prescribed symmetry. The result is unconditional at levels 2, 3, 5, 6, 7, 11, 14 and 15. The prediction at every squarefree level needs a strict spectral bound. The limit is taken at fixed level.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
