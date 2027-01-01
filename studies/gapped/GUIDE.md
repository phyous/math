# Can a perturbation series survive the infinite-chain limit?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#gapped) · [Full paper](../../docs/papers/gapped.pdf) · [Source](../../studies/gapped/paper.md) · [Lean](../../formal/Gapped.lean)

**03 · Quantum many-body physics · Significant · 16/20** · Research draft awaiting independent review

An exact evolution with exponentially decaying interactions transports the ground state. In the infinite magnet the boundary influence on every state in a fixed energy window below the original gap decays exponentially for sufficiently weak perturbations.

## What we found

In a translation-invariant spin chain with finite-range interactions and a unique uniformly gapped ground state on every large ring, the series for the energy per site and local expectations converge in a common neighborhood independent of ring length. Perturbations can vary from site to site. Local expectations retain this property on the infinite line.

[Teufel, Theorem 2.2 on local determination for gapped spin chains](https://arxiv.org/abs/2612.37712)

**Written proof · Partial check**

Finite tests compare series coefficients and check the interval construction. The analytic convergence and bounds on the infinite chain depend on the written proof.

## Why it matters

The total strength of a small field on every site grows with the length. An estimate based on that total alone can leave no usable series for an infinite chain.

**Potential impact 16/20** · Research 4/4 · Practice 2/4 · Advance 3/4 · Reach 2/4

A common convergence radius lets researchers study the response of strongly interacting chains and control boundary errors for an entire low-energy window. The result requires a unique gapped reference and gives no useful numerical radius.

The proof permits analytic response calculations about strongly interacting spin chains and improves boundary estimates throughout a low-energy window.

## Connection to the release

A recent change of coordinates controls the energy cost of a disturbed site in a doubled system. It allows a method previously developed for weakly interacting spins to work around an interacting reference.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

[Search record, objection and recheck](audit.json)

## Proof and calculations

Invert the Hamiltonian on excitations with a weight on the shortest interval containing their support. This keeps the corrections spatially local through infinitely many steps while the remaining error falls quadratically.

Two finite interacting examples match independent rational series through degree six. A separate program checks 290,564 choices of creation supports and 504,616 bounds on changes in interval length.

[Read the argument](../../studies/gapped/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

StudyGapped.connected_join, size_join, extension and oscillation prove the connected-cover bound in Lemma 3 for a fixed exterior pattern. The inverse estimate, convergence and ground-state results remain written proofs.

* [Gapped.lean](../../formal/Gapped.lean) — `connected_join`, `size_join`, `extension`, `oscillation`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The proof gives no numerical radius, does not cover degenerate ground spaces and does not assert analyticity of ordered excitation energies at crossings.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
