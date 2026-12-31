# Can a passive guitar pickup create energy on its own?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#pickup) · [Full paper](../../docs/papers/pickup.pdf) · [Source](../../studies/pickup/paper.md) · [Lean](../../formal/Pickup.lean)

**83 · Electrical engineering** · Research draft awaiting independent review

Pluck a guitar string, then stop it. Without any more energy coming in, a passive coil should never produce a signal that keeps getting stronger. We found that a set of equations designed to model the coil allows exactly that, even when the model includes resistance.

## What we found

We found that the equations in a pickup preprint always predict at least one signal that grows by itself. Flipping a sign still fails on a common hexagonal arrangement. We give a version that conserves energy when resistance is zero.

## Why it matters

An artificial growing signal can spoil a simulation of how the coil rings. Two exact checks can catch mistakes before a large model is fitted to data.

## Connection to the release

Independent of the math release. We use circuit laws and weighted spanning forests.

## Proof and calculations

The equations use one rule for voltage differences between turns and the same direction for adding currents. We added up a property of all the ways the coil can vibrate. That sum forces at least one growing signal. Pairing voltage differences with the reverse operation for currents restores the usual energy balance.

We tested 1,540 weighted networks and three sizes of close-packed coil. Reversing just one sign still failed on the seven-turn example, regardless of winding order. In the energy-consistent alternative, positive resistance makes every nonconstant mode decay.

[Read the argument](../../studies/pickup/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

We check the counting identity, the trace estimate from leaf counts, the growth test and the winding-gap inequality.

* [Pickup.lean](../../formal/Pickup.lean) — `twoForest`, `leaves`, `growing`, `remote`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

This is a mathematical check of the cited preprint. We did not compare the journal equations or measure a physical pickup.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
