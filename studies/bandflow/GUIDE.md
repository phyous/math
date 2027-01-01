# How does a magnetic excitation move when the couplings change?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#bandflow) · [Full paper](../../docs/papers/bandflow.pdf) · [Source](../../studies/bandflow/paper.md) · [Lean](../../formal/Bandflow.lean)

**01 · Quantum many-body physics · Significant · 17/20** · Research draft awaiting independent review

A charged probe can reach a chosen momentum by twisting the ring. In the spin-one Heisenberg chain with small uniform axial chirality, we identify the exact couplings at which the minimum in charge one switches momentum on large rings.

## What we found

In a translation-invariant finite-range spin chain with a simple uniform gap on all large rings, one can vary momentum and small exponentially decaying translation-invariant interactions analytically on a common domain for the excitation Hamiltonians. Away from the spectrum, ring Green functions recover the line response and all fixed derivatives with exponentially small error in length.

[Yarotsky, Theorem 4 on an analytic particle band for weakly coupled spins](https://arxiv.org/abs/math-ph/0411042)

**Written proof · Partial check**

Tests the Green function, mixed derivatives and the symmetry pairing on finite rings. Lean checks inequalities and phases. The analytic domains and exponential comparison require the written proof.

## Why it matters

A finite ring samples only discrete momenta. Differentiating an inferred excitation energy can magnify small errors, especially when several levels meet.

**Potential impact 17/20** · Research 4/4 · Practice 2/4 · Advance 3/4 · Reach 3/4

Extends perturbation theory to the full excitation operator and gives a way to recover velocities, curvature and spectral weights from finite rings. It locates changes of the lowest momentum in a charge sector. The guarantees assume a uniform gap and exact input data.

The common domain supports perturbation theory for the full generator. The finite-volume estimates give a way to recover velocities, curvature and pole weights of isolated excitations in interacting magnets.

## Connection to the release

The proof uses local ground-state transport and a position operator in coordinates where the reference vacuum is a product.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

[Search record, objection and recheck](audit.json)

## Proof and calculations

Control each power of the generator by the number of disturbed sites, transfer the bounds to momentum, then compare the line and ring response away from real frequencies and extend across spectral gaps.

The replay recovers mixed derivatives of a two-particle Green function and checks the chiral level pairing on spin-one rings of lengths six through ten.

[Read the argument](../../studies/bandflow/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

StudyBandflow.capped and reverse_capped verify the number-power inequalities in (11). The declarations translated, interior and seam check the integer exponents of the axial rotation. The operator domains, analytic comparison and asymptotic claims remain written proofs.

* [Bandflow.lean](../../formal/Bandflow.lean) — `differences`, `capped`, `reverse_capped`, `charge_cat`, `moment_cat`, `translated`, `interior`, `seam`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The common domains use a choice of basis on the momentum cover. No accuracy is claimed for pointwise densities inside a continuum or for noisy input. No numerical coupling radius or ring threshold is given.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
