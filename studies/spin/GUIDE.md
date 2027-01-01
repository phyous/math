# What happens when one magnetic pulse turns sideways?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#spin) · [Full paper](../../docs/papers/spin.pdf) · [Source](../../studies/spin/paper/paper.tex) · [Lean](../../formal/Spin.lean)

**200 · Quantum dynamics · Minor · 6/20** · Research draft awaiting independent review

Imagine using two magnetic pulses to turn a single quantum spin. What’s the chance it ends up pointing up when you measure it? With both pulses pointing the same way, the fractions in the exact calculation need just two primes in their denominators, 2 and 7. Turn one pulse 90° and we found 9,587 more.

**Conditional extension · Partial check**

Independent spin calculations check finite denominators. The prediction of infinitely many prime occurrences uses a further unproved assumption. Only the result that survives without the extra hypothesis contributes to the score.

## Why it matters

The result narrows where a new prime can first enter the exact series. Some appear two terms later than their size would suggest.

**Potential impact 6/20** · Research 1/4 · Practice 0/4 · Advance 2/4 · Reach 0/4

A denominator rule limits where primes can first appear in one pulse calculation. It concerns exact coefficients of an exploratory example, with infinitely many hits conditional and no distinct detector signature.

The example proves a restriction on the first term where a prime can appear in one probability series. Infinitely many prime hits require the stated p-curvature hypothesis. The calculation is unconditional for each tested prime.

## Connection to the release

The release’s separate claim about differential equations would imply that new primes keep appearing forever. It is distinct from Langlands reciprocity.

**[Grothendieck’s p-curvature conjecture](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L36044-L36058)**

The statement concerns solutions of differential equations. We use its contrapositive, then give an additional argument explaining how a property of the full spin evolution reaches one measured probability.

[Full source map](../source/APPLICATIONS.md#spin) · [What the statement audit checks](../source/README.md)

## Proof and calculations

See the nonalgebraicity argument and the passage from a matrix equation to a single measurement probability.

We calculated the same effect from the spin’s motion and from a separate quantum equation. Both caught two primes that arrive late. For 5,351 we checked all the way through term 10,701 and found no trace of it.

[Read the argument](../../studies/spin/note.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Proves the two-step readout identity, an algebraic test for a missed prime and a degree inequality. Infinitely many prime hits require the stated mathematical hypothesis.

* [Spin.lean](../../formal/Spin.lean) — `secondHit`, `detection`, `largePrime`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The scan covers primes from 11 through 100,000. Infinitely many hits depend on an unproved hypothesis. A detector would see a smooth probability, with no individually observable prime effects.

Independent review of the argument, evidence and priority is pending.
