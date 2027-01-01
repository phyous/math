# How many peaks can a mixture of bell curves hide?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#ridges) · [Full paper](../../docs/papers/ridges.pdf) · [Source](../../studies/ridges/paper.md) · [Lean](../../formal/Ridges.lean)

**104 · Mixture models · Significant · 13/20** · Research draft awaiting independent review

Some long, nearly parallel ridges first form peaks with other families and then meet each other far away. Three lines there can produce four peaks. The count still improves after subtracting all crossings sacrificed to make the new ones.

## What we found

A mixture of k planar Gaussian densities with equal weights can have at least (2/3 + 1/10368)k² peaks up to a linear error. This exceeds the leading coefficient of two thirds in a recent open question.

[Tarkenton · section 7](https://doi.org/10.5281/zenodo.25646920)

**Written proof · Partial check**

Rational bounds verify local signs. The proof then places arbitrarily many copies and controls the other components. The very small gain rules out a proposed optimal coefficient.

## Why it matters

Counting density peaks can badly overestimate the number of underlying groups. Even the best construction we found in the literature left room for another family of peaks.

**Potential impact 13/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 1/4

Even equal-weight mixtures beat the proposed two-thirds coefficient for the number of peaks. That rules out a candidate optimum, though the gain is tiny and the extra peaks can carry negligible mass.

The gain is a small fraction of the leading term. Because it grows quadratically it rules out the proposed leading coefficient even for equal mixture weights.

## Connection to the release

Gaussian derivative estimates certify concavity on separate rectangles. An arithmetic progression controls the extra peaks and a dimension-lifting lemma propagates a smaller improvement.

## Proof and calculations

Two distance scales support different patterns on the same nearly parallel lines. Choosing the longitudinal shifts and variances preserves equal Gaussian weights while raising the middle ridge at the second scale.

Rational exponential bounds, direct integer enumeration of the matches, and a numerical search of the full secondary patterns with 38, 152 and 608 distinct stationary peaks.

[Read the argument](../../studies/ridges/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the integer counts for the matched triples and the exact rational comparisons used in several local derivative signs. The analytic limits are written out.

* [Ridges.lean](../../formal/Ridges.lean) — `rightInterval`, `leftInterval`, `sumMatched`, `gain`, `periodicSwitch`, `outerSigns`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The leading improvement is small. The proof allows extreme variances, large separations and peaks carrying little probability. It establishes an existence bound, with no claim that a finite sample can resolve those peaks.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
