# Why do equations in a 2015 pickup preprint predict growth?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#pickup) · [Full paper](../../docs/papers/pickup.pdf) · [Source](../../studies/pickup/paper.md) · [Lean](../../formal/Pickup.lean)

**171 · Electrical engineering · Minor · 9/20** · Research draft awaiting independent review

Pluck a guitar string, then stop it. Without any more energy coming in, a passive coil should never produce a signal that keeps getting stronger. We found that a set of equations designed to model the coil allows exactly that, even when the model includes resistance.

## What we found

The printed equations in a 2015 preprint predict a growing signal even with no external source. We found the problem in the way currents are added and checked a repair that respects energy balance. We did not compare the journal version.

[Kotiuga · preprint equation 17](https://arxiv.org/pdf/1508.01246v1)

**Reanalysis · Examples only**

Network tests expose the effect of the sign convention in the printed equations. They do not measure an actual coil assembly.

## Why it matters

An artificial growing signal can spoil a simulation of how the coil rings. Two exact checks can catch mistakes before a large model is fitted to data.

**Potential impact 9/20** · Research 2/4 · Practice 2/4 · Advance 2/4 · Reach 1/4

Every connected capacitance graph in the printed preprint equation admits unphysical growth. An incidence repair restores energy balance. No journal comparison or physical instability is established.

This diagnosis applies only to equations in a 2015 preprint. We did not compare the journal equations. The repair uses a standard pairing of voltage differences and current balance.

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
