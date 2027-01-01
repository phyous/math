# How much variation can every bond in a spin chain tolerate?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#disorder) · [Full paper](../../docs/papers/disorder.pdf) · [Source](../../studies/disorder/paper.md) · [Lean](../../formal/Disorder.lean)

**22 · Quantum magnetism · Significant · 14/20** · Research draft awaiting independent review

With ordinary periodic boundaries the guarantee starts at two sites. For traceless single-site errors alone the budget rises to 0.00004 per site. Separate bounds cover interactions on up to 13 consecutive sites.

## What we found

At unit exchange, arbitrary Hermitian errors of norm at most 0.00001 on every bond leave the spin-one Heisenberg ring gap above 0.10. The result holds from 132 sites even with arbitrary spin rotations on the bonds. On the infinite line the ground state stays unique with gap at least 0.10.

[Thermal input for the spin-one ring, §10.C](https://github.com/phyous/math/blob/main/studies/triplets/paper.md)

**Written proof · Exact certificate**

Checks the numerical tolerances and scale inequalities. Complex matrix products test the cyclic identity. The thermal inputs use two companion papers. The infinite-chain result uses the written proof.

## Why it matters

A perturbation estimate based on the total error becomes useless for a long chain. A per-bond threshold allows errors at every position with no repetition or randomness assumptions.

**Potential impact 14/20** · Research 3/4 · Practice 2/4 · Advance 3/4 · Reach 2/4

Gives a numerical budget for arbitrary errors at every bond and a way to prove uniqueness on the infinite disordered chain. The radii are conservative. The proof does not locate a phase transition.

This turns the qualitative stability theorem into a uniform numerical worst-case budget for disordered rings and the line, using a transfer argument with independent couplings. The examples are mathematical guarantees at conservative radii.

## Connection to the release

Two thermal inputs from the companion spin-one gap calculation start the proof on the clean system. Existing stability theorems for arbitrary perturbations give existence of a tolerance without this numerical value.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

[Search record, objection and recheck](audit.json)

## Proof and calculations

Reflecting a sequence of cells relates the leading singular directions at its two ends to physical Gibbs traces. A cyclic estimate from neighboring pairs permits tripling the length scale at each temperature doubling. Tests on disjoint intervals and two local quantum operations then give infinite-chain uniqueness.

Exact calculations check both tolerances and the bounds at every scale. A second calculation uses 544 complex products to check the handling of phases.

[Read the argument](../../studies/disorder/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

StudyDisorder.cycle and squareStep certify the scalar temperature step. Sparse-probe and two-arc costs are checked in sparse and repairs. The operator estimates, channel construction and infinite-chain limit remain written arguments.

* [Disorder.lean](../../formal/Disorder.lean) — `pairs`, `cycle`, `squareStep`, `sparse`, `repairs`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

These are sufficient radii in operator norm. They do not locate a disorder-driven phase transition or bound the gap of an open chain. The application uses the companion thermal inequalities.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
