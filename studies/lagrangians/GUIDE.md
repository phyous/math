# When do shared planes become dependent?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#lagrangians) · [Full paper](../../docs/papers/lagrangians.pdf) · [Source](../../studies/lagrangians/paper.md) · [Lean](../../formal/Lagrangians.lean)

**22 · Extremal graph theory and finite geometry · Significant · 14/20** · Research draft awaiting independent review

The bound holds on 28 pairs for D ≥ 5 and on all 33 pairs for D ≥ 6. For D ≥ 39 the full weighted sum is asymptotic to 4q^(5−D). The general classification requires D ≥ T−1, where T is the sum of the prescribed dimensions.

## What we found

Four six-edge stars set the sharp exponent 5 − D in a count used in the Sidorenko counterexample. A general rule predicts the leading probability for other graphs, including two exceptions at the dimension threshold.

[OpenAI, A counterexample to Sidorenko’s conjecture, §7.4](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/A-counterexample-to-Sidorenkos-conjecture-September-23-2026/paper.pdf)

**Written proof · Partial check**

Finite counts test stars, spectra, leading terms and ties. A separate Lean submission proves the 5 − D upper bound on exact profiles supported on 28 pairs. The matching lower bound uses the written proof.

## Why it matters

It shows which arrangements of shared planes drive the error in the proof. The same rule handles other prescribed intersection dimensions and pairs that must be disjoint.

**Potential impact 14/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 2/4

The proof gives a sharp limit for a step in the Sidorenko construction and predicts which dependencies dominate in other graphs. The classification works with arbitrary fixed edge dimensions and exclusions. It gives no new bound on the number of vertices in a counterexample.

The result reaches the exact exponent for the weighted residual and classifies the leading dependencies for arbitrary fixed prescribed dimensions. Other parts of the counterexample retain their own thresholds.

## Connection to the release

The dual polar graph gives an averaging operator whose eigenvalues control shared planes. For larger dimensions a first local relation consumes one power of the ambient dimension, while remote dependencies can cost two.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

[Search record, objection and recheck](audit.json)

## Proof and calculations

A spectral estimate controls large edge sets relative to dimension. Ordering the active graph by degrees saves an extra power outside the four stars. A quotient by linear relations treats arbitrary graph labels, including two ties at the threshold.

The checks compare 4,485,600 incidence values, exact star probabilities, 107,727 one-relation cases and finite quotient spaces. An independent census checks 7,282 nonedge prescriptions on twelve examples.

[Read the argument](../../studies/lagrangians/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Local Lean checks the host data, exceptional paths, exponent bounds, conditional recursions and selected support implications. A companion Lean proof gives the restricted upper bound at 5. Optimality, all 33 pairs and the leading terms require the written proof.

* [Lagrangians.lean](../../formal/Lagrangians.lean) — `hostA`, `hostB`, `pathBound`, `threeSteps`, `spectralDegree`, `edgeSaving`, `volumeSaving`, `oneVertexSaving`, `bothVertexSaving`, `monotoneSaving`, `estimateSaving`, `smallDimension`, `singleBound`, `separateNeighbors`, `doubleBound`, `chargeBound`, `restNonpositive`, `largeDimension`, `residual`, `quietTriangle`, `triangleEndpoints`, `commonPartner`, `allSlotCosts`, `discardedDefects`, `hitsMatching`, `fourVertices`, `ties`, `kernelCost`, `leadingHost`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The graph and dimensions stay fixed as the field grows. This estimate alone does not settle the dimension needed for the entire construction.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
