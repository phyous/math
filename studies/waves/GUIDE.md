# Can a box give a fair view in every direction?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#waves) · [Full paper](../../docs/papers/waves.pdf) · [Source](../../studies/waves/paper/paper.tex) · [Lean](../../formal/Waves.lean)

**178 · Particle physics · Minor · 9/20** · Research draft awaiting independent review

A particle in a simulated box can travel in only certain directions at a given momentum. That can make different patterns of motion look alike. We found 102 directions and a way to weight them that separates 25 patterns exactly. We also found the first usable sets for 19 other levels of detail.

[de la Harpe, Pache and Venkov · Proposition 5](https://arxiv.org/abs/math/0505510)

**Conditional extension · Exact certificate**

Positive weights on a particular shell give exact low-order separation. Higher patterns can leak through. The general extension uses extra arithmetic assumptions. Only the result that survives without the extra hypothesis contributes to the score.

## Why it matters

The weights let researchers check whether their simulation is confusing two patterns of motion.

**Potential impact 9/20** · Research 2/4 · Practice 2/4 · Advance 2/4 · Reach 1/4

Finite certificates give the first usable positive sampling shells through cutoff 20, using established symmetry reduction. Physical Hamiltonian weights need separate justification and the growing-cutoff estimate is conditional.

The minima are exact finite benchmarks for angular sampling on single shells. The weights require a separate physical derivation before any use in a lattice Hamiltonian. The growing-shell estimate depends on generalized Riemann hypotheses.

## Connection to the release

The finite result uses Sobolev’s symmetry reduction. Shubin’s variance estimate gives a separate large-shell guarantee under the generalized Riemann hypotheses.

**[Riemann hypotheses for automorphic functions](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637)**

We use a conditional estimate of Shubin for the variation in the number of integer points in a spherical cap. The prediction applies to sufficiently large shells with a squarefree index. The 102-direction example uses index 81, outside that family.

[Full source map](../source/APPLICATIONS.md#waves) · [What the statement audit checks](../source/README.md)

## Proof and calculations

The manuscript contains the finite certificate argument, the minimum search and the extension to large shells.

We tried a finer pattern and saw some of it leak into the answer. The correction also adds 16% to the variance of a simple average under independent, equally noisy measurements. A separate program verified the exact minimum for all 20 levels.

[Read the argument](../../studies/waves/note.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks all 35 even monomial moments through degree eight using four symmetry classes. Sign symmetry supplies the odd terms. The search over smaller shells is separate.

* [Waves.lean](../../formal/Waves.lean) — `size`, `table`, `moments`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

A finite test of angular sampling. These weights would need a separate derivation for use in a lattice Hamiltonian. The large-shell result assumes generalized Riemann hypotheses for GL(2) and Dirichlet functions.

Independent review of the argument, evidence and priority is pending.
