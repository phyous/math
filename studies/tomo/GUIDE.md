# How many copies reveal a low-rank quantum state?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#tomo) · [Full paper](../../docs/papers/tomo.pdf) · [Source](../../studies/tomo/paper.md) · [Lean](../../formal/Tomo.lean)

**51 · Quantum tomography · Significant · 14/20** · Research draft awaiting independent review

The two bounds narrow the known interval at every fixed intermediate rank exponent. At fixed accuracy, polynomial rank needs only a polynomial factor more copies than pure states. All measurement settings in the new algorithm can be chosen before collecting data.

## What we found

At rank equal to the square root of the dimension, a new reconstruction method lowers the known exponent for the number of copies from about 2.48145 to 2.28574. A separate limit on what any method can learn improves the high-rank end of the comparison.

[Physics Commons, low-rank Pauli tomography problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/2885)

**Written proof · Partial check**

Small harmonic bases and compressed measurements check the construction. The copy savings are asymptotic and do not imply efficient classical reconstruction.

## Why it matters

Every measurement consumes a copy. Even a small change in the exponent becomes a large difference as the number of qubits grows.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

New upper and lower bounds narrow the tomography cost at every intermediate rank exponent and give a nonadaptive protocol. Exact exponents and feasible reconstruction times remain open.

Two complementary methods narrow the possible copy-complexity exponents throughout the open intermediate-rank regime, including a polynomial-factor guarantee for polynomial rank.

## Connection to the release

The upper bound uses King's theorem on channels that measure and prepare states. The lower bound uses incidence sums on equal-size subsets and a Gaussian operator norm estimate of Bandeira, Boedihardjo and van Handel.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

## Proof and calculations

Estimate the subspace carrying most of the state's mass by combining outcomes along a binary tree. For the lower bound, combine many matrix entries so their measurement signals largely cancel in every allowed basis.

Tests 70 simulated prefix trees and 510 compressed blocks, 405 adaptive two-copy trees, harmonic bases through ten sites and finite group counts through 68,800 sites. Rational bounds bracket the exponent constants.

[Read the argument](../../studies/tomo/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Proves the cancellation identity on finite incidence lists, the accumulated support error on binary trees and the weighted count of Pauli strings matching each setting.

* [Tomo.lean](../../formal/Tomo.lean) — `gram_empty`, `gram_split`, `incidence`, `support_loss`, `pauli_weight`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Each copy is measured in local Pauli bases with the full outcome retained. The exact intermediate exponents, the value of adapting later settings and the practical speed of reconstruction remain open.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
