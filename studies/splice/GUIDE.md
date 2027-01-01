# How well can a ring predict an infinite magnet’s spectrum?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#splice) · [Full paper](../../docs/papers/splice.pdf) · [Source](../../studies/splice/paper.md) · [Lean](../../formal/Splice.lean)

**05 · Quantum many-body physics · Significant · 16/20** · Research draft awaiting independent review

One can preserve total spin for rotation-invariant interactions. The faster edge rate persists after adding a smooth momentum penalty. For pair forces decaying faster than inverse square by a fixed power, momentum retains its rate and energy can converge more slowly in the bound.

## What we found

In a translation-invariant finite-range spin chain with a unique ground state and a uniform gap on all large rings, the ring and infinite-chain spectra match both ways at bounded energy. Energy and momentum errors are at most of order one over the length. Persistent gap edges converge one power faster.

[Teufel, Corollary 7.1 on periodic gaps](https://arxiv.org/abs/2612.37712)

**Written proof · Examples only**

Checks sharp errors in solvable chains, 350,208 shifts of site patterns, and two cuts on 96 pairs of rings. The propagation, spin projection and infinite-volume comparison rely on the proof.

## Why it matters

A local measurement can miss an excitation spread across a large system. This comparison rules out entire spurious bands in the limit and gives an order of error for finite-size extrapolation.

**Potential impact 16/20** · Research 4/4 · Practice 2/4 · Advance 3/4 · Reach 2/4

The proof connects finite-ring computations to entire excitation spectra. It gives sharp error rates for gaps and allows spin labels and momentum penalties. It needs a uniform gap at all sufficiently large sizes and gives no numerical error bar for a particular ring.

An explicit order of two-way spectral accuracy turns qualitative convergence of a first gap into control of entire energy and momentum diagrams with sharper estimates for band edges.

## Connection to the release

The spin-one Haldane calculation raises a general question about extending a ring result to the infinite magnet. Recent results on preparing doubled spin chains make it possible to change the volume while controlling spectral edges.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

[Search record, objection and recheck](audit.json)

## Proof and calculations

Reconnect two rings and compare large time shifts and translations on either side of the cut. For the edge estimate, average over positions of an interval where the spins can be returned to vacuum in a transformed representation.

Direct checks cover sharp energy shifts, spin labels with a signed momentum penalty, 350,208 shifts of occupation patterns and 96 pairs of rings with specified cuts.

[Read the argument](../../studies/splice/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

StudySplice.far and StudySplice.endpoint convert finite scalar moment bounds into existence of mass near an edge. The operator estimates, dynamics and passage to infinite volume remain written proofs.

* [Splice.lean](../../formal/Splice.lean) — `far`, `endpoint`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The bounds compare spectral points. They allow nearby momenta, do not match multiplicities and give no numerical error constant for a chosen ring size. The interaction must be translation invariant.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
