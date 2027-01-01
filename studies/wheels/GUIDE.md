# How small can the matrices in a graph counterexample be?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#wheels) · [Full paper](../../docs/papers/wheels.pdf) · [Source](../../studies/wheels/paper.md) · [Lean](../../formal/Wheels.lean)

**16 · Extremal graph theory · Significant · 14/20** · Research draft awaiting independent review

The test at size twelve uses 44 orders for revealing the point labels. A new estimate uses the constraint that a path of intersections must return to its starting point.

## What we found

Twelve is the smallest even matrix size for which the full set of moment formulas in OpenAI’s 35-vertex Sidorenko construction holds. At size ten a single event contributes 2,048 times the predicted limit as the field grows.

[OpenAI, A counterexample to Sidorenko’s conjecture, Table 1 and Lemma 3.1](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/A-counterexample-to-Sidorenkos-conjecture-September-23-2026/paper.pdf)

**Written proof · Exact certificate**

Two integer programs verify the dimension-twelve inequalities. Separate walk calculations test the transition law. The conditioning, subspace spectrum and transfer to moments require the written proof.

## Why it matters

Earlier proofs used large matrices to keep rare coincidences from dominating the count. The sharp threshold separates coincidences that wash out as the field grows from those that change the leading answer.

**Potential impact 14/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 2/4

Determines the smallest matrix size for all the moments in the original 35-vertex construction. A way to bound the cost of closing a cycle could be useful in other incidence counts. This result leaves the field size and the smallest host graph open.

Determines the smallest matrix size for all the moments in the original 35-vertex construction. A way to bound the cost of closing a cycle could be useful in other incidence counts. This result leaves the field size and the smallest host graph open.

## Connection to the release

The proof uses how likely a walk among subspaces is to return home. That probability captures a constraint missed when revealing the faces in a tree.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

[Search record, objection and recheck](audit.json)

## Proof and calculations

If all thirteen point labels coincide, a single event rules out every smaller even size. For twelve, we compare two walks among subspaces and check 40,040 local inequalities with integer arithmetic.

Two verifiers check the complete certificate. Further comparisons cover 6,962 short cycles by enumeration and 8,000 six-step walks by exact spectral calculations.

[Read the argument](../../studies/wheels/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Seven results include a positive matrix comparison, a bound splitting one exponent over six faces and extraction of a strict saving. The geometry, spectra and exhaustive integer calculation remain separate.

* [Wheels.lean](../../formal/Wheels.lean) — `dotBound`, `majorant`, `traceBound`, `wheelSplit`, `selectSide`, `vMinimum`, `diagonal`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The 35-vertex counterexample is due to OpenAI. Our result concerns its full family of moments as the field grows. It gives no explicit field size, smallest graph or improvement to the separate residual score.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
