# Can more photon modes make three-level entanglement reliable?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#fusion) · [Full paper](../../docs/papers/fusion.pdf) · [Source](../../studies/fusion/paper.md) · [Lean](../../formal/Fusion.lean)

**47 · Quantum optics · Significant · 14/20** · Research draft awaiting independent review

For every fixed output dimension d above two, success with local filtering tends to a constant between 1/(d−1) and (d−2)/(d−1). The three-level ceiling of one half holds at every input dimension. For d at least four, a positive success probability is possible without filters even as the number of input modes grows.

## What we found

For a three-level output, success can approach one half but can never exceed it. If the surviving photons cannot be filtered, the optimal probability falls in proportion to the inverse of the number of input modes.

[Üstün and Gullans, Conclusion, page 6](https://arxiv.org/abs/2612.43102v1)

**Written proof · Partial check**

Finite optical circuits test the construction. The ceiling over all allowed circuits needs the proof and the restrictions on extra photons and switching.

## Why it matters

Two-level outputs can succeed almost every time as the input dimension grows. A three-level device faces a different limit, even with a freely chosen output subspace.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

The sharp 50% ceiling for three-level outputs rules out the near-certain success possible with two levels. This limits optical circuit design with the minimum number of extra photons and no adaptive switching.

A sharp three-level ceiling and a gap below certainty at every higher fixed output dimension limit how far larger input states can improve minimal-photon fusion.

## Connection to the release

Cauchy–Binet, singular values, polar decomposition and complex interpolation turn a physical measurement problem into a bound on a small random matrix.

## Proof and calculations

A signed sum of optical amplitudes bounds three-level success by a conserved quantity. At any fixed output dimension, weighted transfer vectors can be replaced by orthogonal ones at small total cost, leading to a random matrix on independent labels.

Checks 62,720 optical records exactly, plus 64 four-port choices and 3,267 Fourier port assignments. An optional test checks 6,602 more records and 5,440 random-matrix label tuples.

[Read the argument](../../studies/fusion/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the three-mode alternating matrix identities, the scalar eigenvalue argument, the finite trace inequality and a product-vector error inequality on rational data.

* [Fusion.lean](../../formal/Fusion.lean) — `alternating`, `square_alternating`, `characteristic`, `hollow`, `two_row`, `center`, `frame`, `tensor_change`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The circuit uses one fixed passive interferometer, exactly d−2 auxiliary photons and ideal counting. The input pairs are maximally entangled. More photons, adaptive optical measurements and approximate outputs are outside the bounds.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
