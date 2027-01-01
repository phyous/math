# Where do isolated excitations end in a gapped spin chain?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#dispersion) · [Full paper](../../docs/papers/dispersion.pdf) · [Source](../../studies/dispersion/paper.md) · [Lean](../../formal/Dispersion.lean)

**02 · Quantum many-body physics · Significant · 16/20** · Research draft awaiting independent review

The result respects total spin for rotation-invariant interactions. Local probes detect every spectral window at every momentum, even at a crossing or a threshold.

## What we found

Consider a translation-invariant finite-range spin chain with a unique ground state and a uniform gap on every large ring. In a continuous choice of momentum fibers, at every momentum the essential excitation energies of the infinite chain are exactly sums of two positive excitation energies with that total momentum. Elsewhere the spectrum locally follows finitely many analytic curves.

[Bachmann, Dybalski and Naaijkens, §4 on the existence of isolated mass shells](https://arxiv.org/abs/1412.2970)

**Written proof · Examples only**

A solvable pair model and 75,660 cut tests check examples. The classification for arbitrary interaction strength uses written operator arguments.

## Why it matters

A sharp line in an energy measurement may describe an elementary excitation or may lie among many states built from separated excitations. The result identifies where isolated levels of finite multiplicity are possible.

**Potential impact 16/20** · Research 4/4 · Practice 2/4 · Advance 3/4 · Reach 2/4

Identifies where a continuous band can begin without first finding the elementary excitations. This opens questions about scattering, triplet dispersion and finite-size errors even in strongly interacting chains. It does not prove scattering completeness.

The classification supplies a criterion for discrete excitation branches in strongly interacting magnets without identifying particles in advance.

## Connection to the release

A recent preparation theorem maps two copies of the vacuum to independent sites. It bounds the number of disturbed sites even when the physical excitations spread over the whole system.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

[Search record, objection and recheck](audit.json)

## Proof and calculations

Correct the position of the first disturbed site so that physical translation shifts it exactly by one. In the resulting momentum representation, show that a state can spread over arbitrarily large diameters precisely at energies of separated pairs.

The pair example passes 1,275 exact moment comparisons. A finite-pattern challenge checks 75,660 cuts after changing coordinates by an alternating circuit.

[Read the argument](../../studies/dispersion/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

StudyDispersion.disagreement, near and both_sides verify the cut counts, boundary loss and separation in (11)–(12). Construction of the analytic representation, support and essential-spectrum identities remain written proofs.

* [Dispersion.lean](../../formal/Dispersion.lean) — `overlap`, `disagreement`, `union_bound`, `near`, `both_sides`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The hypothesis concerns all sufficiently large periodic rings. The theorem determines spectral sets. It allows flat bands and extra levels inside continua and gives no scattering completeness result.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
