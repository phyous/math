# Can two viewpoints squeeze a diffraction pattern onto one line?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#visible) · [Full paper](../../docs/papers/visible.pdf) · [Source](../../studies/visible/paper.md) · [Lean](../../formal/Visible.lean)

**119 · Mathematical diffraction · Minor · 11/20** · Research draft awaiting independent review

On a sheet of graph paper, pick two neighboring dots. Keep only dots that have an unobstructed sightline to both. If you shine a wave through that pattern, you get many tiny peaks. Zoom toward the middle, ignoring the central spot, and the peaks on one straight line carry nearly all the light. In November 2026 Keraitis showed that for a related pattern with one viewpoint the light near the center gathers on many lines, and each keeps a share. With two viewpoints a single line takes over.

## What we found

Keep the grid points you can see from two neighboring spots. We prove that almost all the scattered light near the center of the ideal pattern falls on one line, perpendicular to the two viewpoints. The proof needs a small correction to a recent formula.

**Equivalence · Partial check**

A finite intensity calculation detects the missing factor. The concentration law uses an infinite grid. The finer error estimate is equivalent to an unresolved hypothesis. The score covers the reduction. It gives no credit for resolving the open statements.

## Why it matters

A detector that masks one thin line can miss most of the signal. Leaving out the factor predicts a different distribution even at very large scales.

**Potential impact 11/20** · Research 2/4 · Practice 1/4 · Advance 3/4 · Reach 1/4

Correcting a composite-denominator intensity changes a concrete diffraction prediction and leaves almost all near-origin power on one axis. The limit assumes an infinite grid and ideal resolution.



## Connection to the release

The concentration on a line and the formula correction are unconditional. A separate error estimate for a Gaussian detector on that line is equivalent to the ordinary Riemann hypothesis. It only restates the hypothesis and gives no evidence for it.

**[The ordinary Riemann hypothesis](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)**

The detector estimate after subtracting two explicit terms holds precisely under the ordinary Riemann hypothesis. It concerns a Gaussian response on the positive vertical ray. The main direction result and the correction do not require that hypothesis.

[Full source map](../source/APPLICATIONS.md#visible) · [What the statement audit checks](../source/README.md)

## Proof and calculations

We count the peaks that lie on the preferred axis and bound the total strength of all the others. A direct sum over a small grid shows that a formula of Kumar and Ospina leaves out one factor. Without that factor the light would not settle on one line.

We counted 161 allowed cells in a 15-by-15 test. The two predicted intensity numerators are about 0.382 and 2.618. A direct calculation at 1,189 frequencies agrees with the correction. Lean verifies the polynomial disagreement exactly.

[Read the argument](../../studies/visible/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Counts the 161 cells in the local example, computes the pair differences and verifies that the two predicted numerators differ by a quantity whose square is five. The asymptotic results use the written proof.

* [Visible.lean](../../formal/Visible.lean) — `direct`, `pairs`, `reduction`, `distinguish`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

An infinite square grid and an ideal mathematical diffraction pattern. We take the infinite-grid limit first and remove the central peak. The numbers do not measure the performance of a physical detector.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
