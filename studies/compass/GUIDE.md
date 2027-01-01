# How can a ring look even and still favor a direction?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#compass) · [Full paper](../../docs/papers/compass.pdf) · [Source](../../studies/compass/paper.md) · [Lean](../../formal/Compass.lean)

**109 · Geometry and number theory · Significant · 13/20** · Research draft awaiting independent review

Stand at a grid point and draw a circle through other points. Draw an arrow to each one. To look for a preference along an axis, double each arrow’s angle from horizontal. If the new arrows add to zero, the ring passes that test. Other angle multipliers detect different patterns. Bannai and Miezaki asked this in 2010 and settled the grids with few ideal classes. Dias bounded how large the imbalance can be on a typical ring. A bound on size cannot rule out an exact zero, which is what we rule out, on almost all rings rather than all of them.

## What we found

Bannai and Miezaki conjectured in 2010 that no ring of points on a flat grid passes the angular test. We prove the density version. The imbalance survives on almost all occupied rings of every primitive planar grid. The claim for every single ring stays open.

**Conditional extension · Partial check**

The density result follows from a count of the exceptional rings. Finite angular sums test the mechanism. The sharper extension needs an extra spectral input. Only the result that survives without the extra hypothesis contributes to the score.

## Why it matters

Computer models use evenly weighted directions to imitate a smooth circle. An average can look right and still have a systematic error. Our result tells designers when exact cancellation is too much to expect.

**Potential impact 13/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 1/4

Simultaneous angular nonvanishing handles almost every occupied radius across class numbers. It narrows the design conjecture but cannot exclude every exceptional radius.



## Connection to the release

The typical-ring result uses established math. A separate bound on how far to search for specially chosen rings invokes a Riemann hypothesis for the relevant number fields.

**[Riemann hypotheses for ring class fields](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)**

The density theorem, the discrepancy estimate and the existence of suitable new levels are unconditional. For an explicit bound on how large the chosen primes must be, we use the degree-one Riemann hypothesis for the zeta functions of the relevant ring class fields.

[Full source map](../source/APPLICATIONS.md#compass) · [What the statement audit checks](../source/README.md)

## Proof and calculations

A prime factor adds two shifted groups of directions. For a fixed partial product and test, only one new prime per pair of classes can cause a given cancellation. Counting the rare exceptions and the rings lacking enough shifts proves the result.

Five angular tests on 126,931 occupied rings across 512 forms gave 634,655 nonzero sums. Changing to a lower frequency produced 1,822 exact zeros where the field symmetry permits them.

[Read the argument](../../studies/compass/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Proves the cancellation determinant, growth of a translated support, the step count and a conductor identity. Unique factorization of ideals and the analytic counting argument are on paper.

* [Compass.lean](../../formal/Compass.lean) — `forbiddenRatio`, `weakExpansion`, `strictExpansion`, `newClass`, `fills`, `conductor`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The result concerns primitive integral planar grids and counts occupied radii in the limit. It tests frequencies allowed by the underlying number field. The discrepancy bound is for fundamental discriminants. The full conjecture about every ring stays open in general, and the bound on how far to search for a chosen ring is conditional.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
