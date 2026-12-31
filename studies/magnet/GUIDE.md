# Can two magnets look identical at every temperature?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#magnet) · [Full paper](../../docs/papers/magnet.pdf) · [Source](../../studies/magnet/paper.md) · [Lean](../../formal/Magnet.lean)

**54 · Statistical physics** · Research draft awaiting independent review

The two rings contain the same kinds of bonds in different orders. Every bulk measurement derived from the partition function agrees. With the field off, even averaging pairs at every distance leaves a tie. In a field, a single three-step comparison breaks it for all unequal bond strengths.

## What we found

Two arrangements of strong and weak bonds around 12 spins have identical bulk thermodynamics. We showed how to tell them apart at any positive finite temperature. Turn on a uniform field and compare spins three places apart.

## Why it matters

We show why measuring every pair distance without a field can still miss the difference. Turning on a field and checking one distance can reveal which pattern a model magnet has.

## Connection to the release

Independent. We used transfer matrices, thermal spin sums and cyclic words.

## Proof and calculations

We identify the first ambiguous size by a full search, prove identical bulk behavior by reversing matrix blocks, and factor the difference of the three-step correlations. The sign survives any number of repeats, even in the infinite-chain limit.

The code checked 8,184 bond words and 8,192 spin configurations for the last pair. At one setting the three-step correlations were about −0.0283 and +0.0258. A separate exact calculation repeated the pattern four times.

[Read the argument](../../studies/magnet/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the 40-term correlation factorization and two identities used for repeated rings. The minimality enumeration and infinite-length argument are separate.

* [Magnet.lean](../../formal/Magnet.lean) — `separates`, `localTrace`, `recurrence`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

This is an exact classical Ising model. The order of bonds is fixed, the field is uniform and pair measurements are averaged around the ring. A small field can give a signal too weak to resolve experimentally.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
