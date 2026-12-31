# How much does a shortcut for simulating atoms leave out?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#blockade) · [Full paper](../../docs/papers/blockade.pdf) · [Source](../../studies/blockade/paper.md) · [Lean](../../formal/Blockade.lean)

**62 · Quantum many-body physics** · Research draft awaiting independent review

Excite every other atom in a row, then allow individual atoms to switch only when both neighbors are quiet. There are many possible orders. The shortcut groups them by how many atoms have switched. Two orders can land in the same group but have different ways back.

## What we found

We reproduced a formula for how far an atomic chain strays from a simplified sequence of spin flips. The error survives as the chain grows, even though it shrinks relative to one ideal step.

## Why it matters

We can calculate the missing coupling for hundreds of sites without tracking every quantum state. This helps test models of atomic chains that nearly return to their starting patterns.

## Connection to the release

This reproduction uses the established mapping of a quantum spin chain to a gas of rods. Denis Titov reported the result earlier. The study is outside our discovery count.

[Prior result](https://github.com/DTitovAI/physics-commons-research/blob/563d525fde30008ce2590d627c0d23825837d576/pc-352-bulk-leakage/proof.md) · We list this study as a reproduction.

## Proof and calculations

We count the allowed orders with a model of rods of different lengths. Swapping two local arrangements gives the same weight and a different backward step. This proves the discrepancy survives at every fixed interior fraction.

Direct spin flips and backward projections through 18 sites check the counting method. Exact sums at up to 192 sites test the limiting formula. The relative squared error falls like the reciprocal of the chain length.

[Read the argument](../../studies/blockade/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the variance from any number of local rearrangements, a tile-count identity and a series subtraction. The limiting calculation is a written proof.

* [Blockade.lean](../../formal/Blockade.lean) — `residualFloor`, `diagonal`, `dilute`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

We quantify a single action of the Hamiltonian for a standard model with adjacent excitations forbidden. Predicting a full return also requires knowing how the omitted states evolve.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
