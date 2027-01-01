# How a short step predicts the cost of a longer one in 3SUM

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#twosided) · [Full paper](../../docs/papers/twosided.pdf) · [Source](../../studies/twosided/paper.md) · [Lean](../../formal/Twosided.lean)

**68 · Integer 3SUM · Significant · 13/20** · Research draft awaiting independent review

The earlier estimate could lose the square of the ratio of two fee increases. For one test with a second step about 20 times as large as the first, it gave a factor of 288 on the payment change. The new estimate gives about 20.07.

## What we found

In a model for pricing tensor computations, a sufficiently small initial payment change bounds the effect of a larger fee increase with a factor linear in the ratio of the steps. Applied to a recent integer 3SUM analysis, the result lowers the claimed time exponent from 1.81453948 to 1.81453865.

[Vassilevska Williams, Faster Integer 3SUM via Correlated Encodings, Appendix A](https://github.com/virgito/integer-3sum/tree/2362fd2746a82000f27634b9adcf63910d61816e)

**Conditional extension · Exact certificate**

Exact arithmetic checks 46 cases, with separate tests of 736 corners and 37,162 cancellation groups. Lean checks the central scalar theorem under its hypotheses. The algorithm uses a recent written proof. Only the result that survives without the extra hypothesis contributes to the score.

## Why it matters

Given a list of integers, do three different positions sum to zero? A recent algorithm groups many possible sums into a single polynomial computation. Its cost depends on how quickly the work can shift between inputs.

**Potential impact 13/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 1/4

The new bound replaces a quadratic loss with a linear one and has the best possible leading constant in this model. It also controls how smoothly the prices vary. The 3SUM gain is tiny and gives no measured speedup.

Under explicit analytic assumptions we prove a linear propagation bound with sharp leading constant and obtain local regularity of the multivariate pressure. The resulting application to integer 3SUM depends on the recent preprint. The tiny exponent change alone would not warrant the rating.

## Connection to the release

Treat the charge on one input as an adjustable fee. A bound on the payment change after a small increase can control a much larger increase if the initial change is sufficiently small.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

[Search record, objection and recheck](audit.json)

## Proof and calculations

First let the other fees move to keep their input widths fixed. The payment on the remaining input then bends in a known direction. Rescaling the fees turns this into an estimate when only one fee changes.

Rational arithmetic bounds all 46 cases. A separate calculation checks the 736 corners of these cases and 37,162 small groups used in the cancellation rule.

[Read the argument](../../studies/twosided/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

The site proof checks the two algebraic case bounds. A Lean supplement checks scalar convexity, quadratic minimization and transfer under stated hypotheses. The multivariate analysis, tensor reduction and word-RAM algorithm rely on written arguments.

* [Twosided.lean](../../formal/Twosided.lean) — `propagate`, `far`, `near`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The linear bound assumes a two-point curvature inequality and a small initial response. The 3SUM application uses the written proofs of a recent preprint for polynomially bounded integers, including signed counts at every target. The gain is asymptotic.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
