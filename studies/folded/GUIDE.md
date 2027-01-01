# Can a sensor add mirror pixels and still recover a signal?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#folded) · [Full paper](../../docs/papers/folded.pdf) · [Source](../../studies/folded/paper.md) · [Lean](../../formal/Folded.lean)

**67 · Signal reconstruction · Significant · 14/20** · Research draft awaiting independent review

The new rule pairs frequency measurements so that one inherited phase error cancels in each pair. Even after discarding an eighth of the readings, the inherited error on newly estimated phases is at most five sevenths of the earlier maximum before adding measurement noise.

## What we found

A sensor that adds opposite sides of each shifted view can still recover a typical signal up to shift, reversal and one invisible alternating pattern. We prove two rank conjectures and give a decoder whose noise amplification can stay bounded as length grows.

[Weicht and Wein · two rank conjectures](https://arxiv.org/abs/2606.11701)

**Written proof · Partial check**

Rank tests and reconstructions exercise selected lengths. The analytic rank proof and probabilistic stability result impose different conditions on signal length and phase.

## Why it matters

A direct test for the method had already stalled at a half-length of 32. The proof replaces that growing calculation with one determinant of order 20. A separate reconstruction rule cancels phase errors that could otherwise accumulate at each doubling.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

Two symbolic rank results and a phase decoder with bounded local error transfer extend recovery to folded measurements. The stability result needs random phases and restricted lengths.

The proof resolves two rank conjectures at once and gives a reconstruction method with an explicit noise guarantee under additional hypotheses.

## Connection to the release

Algebraic independence and a short reflection cycle prove the ranks. Antisymmetry cancels inherited errors in the decoder.

## Proof and calculations

A local determinant controls products on two frequency pairs. Three reflections around a triangle force every remaining coefficient to vanish. A separate sign decoder pairs observations to control noise.

Direct full-rank tests through 2414 columns, a length-eight ambiguity, a reconstruction from folded spatial views and perturbed phase tests up to length 1024.

[Read the argument](../../studies/folded/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks a modular inverse for the four-frequency minor and two integer error-budget inequalities. The rank extension and probability arguments are on paper.

* [Folded.lean](../../formal/Folded.lean) — `localRank`, `contraction`, `pairedBound`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Generic rank holds for half-lengths divisible by four. The uniform noise bound uses lengths that are powers of two from 16 and independent uniform phases. It is local and its threshold is conservative. Spectral zeros can prevent recovery.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
