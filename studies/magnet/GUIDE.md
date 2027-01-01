# Which spin measurement distinguishes two rings with the same bulk behavior?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#magnet) · [Full paper](../../docs/papers/magnet.pdf) · [Source](../../studies/magnet/paper.md) · [Lean](../../formal/Magnet.lean)

**164 · Statistical physics · Minor · 9/20** · Research draft awaiting independent review

The two rings contain the same kinds of bonds in different orders. Every bulk measurement derived from the partition function agrees. With the field off, even averaging pairs at every distance leaves a tie. In a field, a single three-step comparison breaks it for all unequal bond strengths.

## What we found

A known pair of twelve-bond rings has identical bulk thermodynamics. We found a way to tell them apart at any positive finite temperature. Apply a nonzero uniform field and compare spins three places apart. This works for every repetition of the pair.

[Earlier pair and minimal length · Lawton et al.](https://arxiv.org/abs/1312.1261)

**Written proof · Partial check**

Enumeration and spectra test the twelve-bond pair. An analytic comparison extends separation beyond the sampled temperatures.

## Why it matters

We show why measuring every pair distance without a field can still miss the difference. Turning on a field and checking one distance can reveal which pattern a model magnet has.

**Potential impact 9/20** · Research 2/4 · Practice 2/4 · Advance 2/4 · Reach 1/4

A three-site separation in a nonzero field distinguishes a known pair of thermodynamically identical rings through arbitrary repetitions. Detectability may fail at small field and this does not reconstruct general rings.

The pair and minimal length appear in Lawton, Louder and McReynolds. Our contribution is a way to distinguish that particular pair in an Ising model, including arbitrary repetitions.

## Connection to the release

Independent. We used transfer matrices, thermal spin sums and cyclic words.

## Proof and calculations

We recheck the known twelve-bond ambiguity by enumeration and matrix products, then factor the three-site correlation difference. Its sign cannot change as the same block is repeated.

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
