# How much can a quantum precision bound overpromise?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#precisiongap) · [Full paper](../../docs/papers/precisiongap.pdf) · [Source](../../studies/precisiongap/paper.md) · [Lean](../../formal/Precisiongap.lean)

**52 · Quantum metrology · Significant · 14/20** · Research draft awaiting independent review

At the maximally mixed state, with d parameters in dimension d, the collective benchmark equals d, the relaxation grows as d to the power 3/2 and the single-copy cost grows as d squared. An explicit 25-parameter Pauli example gives the three exact costs 25, 125 and 156.25.

## What we found

The best single-copy measurement can cost arbitrarily more variance than a widely studied matrix bound predicts. In one family the discrepancy grows as the square root of the system dimension.

[Matrix bounds · Das and coauthors](https://arxiv.org/abs/2405.09622)

[Das et al. · matrix bounds and their interpretation](https://arxiv.org/abs/2405.09622)

**Written proof · Partial check**

The code builds the Pauli witness and tests the matrix bounds. The stronger high-dimensional construction relies on the concentration argument. The examples need specially chosen probes.

## Why it matters

Estimates of the benefit of measuring many quantum systems together often use a computable lower bound for measuring copies individually. The actual benefit can exceed that estimate by an unbounded factor.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

A widely used estimate can understate the cost of measuring copies one at a time by an arbitrarily large factor. That rules out a universal shortcut for planning these experiments. The largest possible gap is still unknown.

A frequently used relaxation can underestimate the cost of real single-copy measurements by an arbitrarily large factor. The example gives a quantitative separation.

## Connection to the release

Das and coauthors distinguished the relaxed cost from what can actually be achieved. A later unrefereed question asked whether the gap could grow without bound. We build explicit examples where it does.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

## Proof and calculations

Control of a partially transposed matrix gives matching upper and lower certificates for the relaxation. The Fisher information of a real measurement is more constrained. In an exact second construction the two costs reduce to different graph quantities.

Constructs Pauli operators and primal and dual matrices, checks graph powers through 125 parameters, tests conditional Gaussian covariances directly and verifies 140 nonuniform-state contractions.

[Read the argument](../../studies/precisiongap/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Proves the weighted contraction with its special diagonal term, a five-cycle edge inequality and polynomial identities for the pentagon certificates. The operator arguments are on paper.

* [Precisiongap.lean](../../formal/Precisiongap.lean) — `sq_nonneg`, `contraction_squares`, `contraction_bound`, `cycle_bound`, `pentagon_certificate`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The random construction proves existence. The exact examples use many qubits. These are local asymptotic costs and the largest possible discrepancy as a function of dimension is still unknown.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
