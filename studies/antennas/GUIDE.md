# How far can we space out receivers if one might fail?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#antennas) · [Full paper](../../docs/papers/antennas.pdf) · [Source](../../studies/antennas/paper/paper.tex) · [Lean](../../formal/Antennas.lean)

**05 · Signal processing** · Research draft awaiting independent review

A pair of receivers can measure a signal at the distance between them. We found four ways to place 20 receivers on a line so that even if one in the middle dies, every distance from 1 to 72 is still available. A published design reached 66.

[Earlier design · Table 6](https://arxiv.org/pdf/2507.10706)

## Why it matters

The longer span helped distinguish nearby signals in simulations, at the cost of a larger footprint.

## Connection to the release

The search uses integer distances and exhaustive enumeration. It needs no theorem from the release.

## Proof and calculations

The paper describes the search and its upper bounds. Two enumerators, the saved census and simulation controls accompany the paper.

Two search programs checked the hard cases. The supplied independent checker goes through the saved layouts and tries each possible interior failure.

[Read the argument](../../studies/antennas/paper/paper.tex) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks all four 20-receiver witnesses and proves coverage of every gap from 1 through 72 after any interior failure. Exhaustiveness and maximum span use separate programs.

* [Antennas.lean](../../formal/Antennas.lean) — `census`, `robust`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Both end receivers are protected. Losing an endpoint or two receivers changes the problem. The signal experiment is simulated.

Independent review of the argument, evidence and priority is pending.

[Original explainer](https://phyous.github.io/sensor-arrays/) · [Source snapshot](https://github.com/phyous/sensor-arrays/tree/e7ba6f24ff56191aa8b1055bf580156079ef7111)
