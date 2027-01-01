# When do pairwise constraints change a random matrix’s kernels?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#transition) · [Full paper](../../docs/papers/transition.pdf) · [Source](../../studies/transition/paper.md) · [Lean](../../formal/Transition.lean)

**18 · Random matrices and finite geometry · Significant · 14/20** · Research draft awaiting independent review

For n rows, T = n + O(1) columns and positive degree bound Δ, the sharp worst-case total variation order is min(1,(T/Δ)q^(−n+2Δ)). At bounded degree and bounded labels the intersection model has sharp worst-case order nq^(−n/2).

## What we found

For square matrices over a fixed odd finite field, the joint law of both kernels approaches the unrestricted law uniformly exactly when the allowed pairing degree falls below half the dimension by a growing gap. Bases of shared Lagrangian subspaces have a different sharp error rate.

[OpenAI, Sidorenko construction, sections 5 and 7.4](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/A-counterexample-to-Sidorenkos-conjecture-September-23-2026/paper.pdf)

**Written proof · Numerical test**

Exact enumerations compare both kernels and 12,288 four-column laws. The large-rank bound, geometric transfer and limiting orders need the proof.

## Why it matters

The two kernels record all linear relations on either side of a matrix. A rank comparison alone can miss dependence concentrated on particular coordinates or subspaces.

**Potential impact 14/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 2/4

Identifies a sharp threshold for the positions of both kernels under dependent constraints. It also quantifies the different error caused by shared subspaces. The field stays fixed and the longer rectangular case still has a gap.

A sharp uniform threshold for both actual kernel subspaces also separates two natural models of dependent random columns.

## Connection to the release

A zero symplectic pairing forces two vectors to be perpendicular. Two intersection lines at a vertex meet the stronger requirement of belonging to a common Lagrangian. Their different coincidence rates distinguish the kernel laws.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

[Search record, objection and recheck](audit.json)

## Proof and calculations

A two-row elimination counts alternating matrices of each rank, even after shifting prescribed entries. One subspace inversion or interpolation on possible radical dimensions controls both kernels. Weighted Lagrangian lifts then account for local relations.

All 531,441 matrices of size four by three over three elements were tested against signed moments under 64 prescriptions. Additional checks count exact two-path distances, alternating types and geometric tails.

[Read the argument](../../studies/transition/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Lean proves the signed Gaussian recurrence cancellation, truncation bound and exponent comparisons. Counting subspaces, the Fourier identity, transfer estimates and probability laws are proved in writing.

* [Transition.lean](../../formal/Transition.lean) — `base`, `zeroAbove`, `gaussianNonnegative`, `cancellation`, `inversion`, `truncation`, `layerExponent`, `shortCorrection`, `longCorrection`, `localDefect`, `spectralCost`, `squareNonneg`, `smallLoss`, `largeLoss`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The field is fixed as dimensions grow. Longer matrices have additional hypotheses. At T = 4n the square threshold can fail even at degree below n/3.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
