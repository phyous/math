# Where should the second exit go?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#billiards) · [Full paper](../../docs/papers/billiards.pdf) · [Source](../../studies/billiards/paper/paper.tex) · [Lean](../../formal/Billiards.lean)

**02 · Classical mechanics** · Research draft awaiting independent review

Imagine particles bouncing around a perfectly round room with two tiny exits. Putting the exits directly opposite each other lets some particles bounce back and forth for ages. Move one exit sideways by 38% of its width and, very late in the experiment, about 13% fewer particles are still inside.

## Why it matters

The shift can help the last particles escape without widening the openings. It can slow escape early on.

## Connection to the release

The placement rule works independently. We propose that a sharper prediction for how many remain is equivalent to the Riemann hypothesis.

**[Riemann hypothesis](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)**

For the proposed test we move an opening by exactly three eighths of its width. We ask how quickly the error in the survival prediction shrinks. The optimum offset of about 0.382 widths is a different result.

[Full source map](../source/APPLICATIONS.md#billiards) · [What the statement audit checks](../source/README.md)

## Proof and calculations

See the global placement argument, the single survival probability criterion and the finite sign certificates.

We compared every possible separation at five exit sizes and simulated 16.8 million paired trajectories. Two separate programs agreed on the results of all 44 sign tests. In the toughest case, changing the inputs by just three parts in 100 billion in opposite directions can reverse the sign.

[Read the argument](../../studies/billiards/note.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the square identity for the half-turn optimum, two finite correction constants and the four-size filter. It does not certify the global argument or the Riemann hypothesis.

* [Billiards.lean](../../formal/Billiards.lean) — `square`, `root`, `values`, `filter`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Equal openings, point particles and mirror-like reflections only. The percentage is relative to the small number still inside with opposite exits. We make no prediction for actual buildings or crowds. The proposed equivalence leaves the Riemann hypothesis open.

Independent review of the argument, evidence and priority is pending.
