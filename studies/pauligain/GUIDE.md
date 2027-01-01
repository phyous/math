# How many yes-or-no tests measure quantum fidelity?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#pauligain) · [Full paper](../../docs/papers/pauligain.pdf) · [Source](../../studies/pauligain/paper.md) · [Lean](../../formal/Pauligain.lean)

**23 · Quantum estimation · Significant · 14/20** · Research draft awaiting independent review

At fixed confidence the optimal count scales as D divided by ε² log(2 + D ε²), for target dimension D and additive error ε. For random gates D is the square of the gate dimension. Requiring physical channels also improves the worst sensitivity to errors in all Pauli expectations by a factor of order √log D.

## What we found

For a typical random target, fixed-accuracy fidelity estimation needs about the dimension divided by its logarithm in binary Pauli tests, up to constant factors. At very high precision the logarithmic saving disappears.

[Fawzi, Oufkir and Salzmann, Proposition 4 and equation (111)](https://doi.org/10.1103/qd1c-1fk9)

**Written proof · Partial check**

The sign and moment calculations support the proof. The matching sample bounds use an argument over random targets and do not bound classical processing time.

## Why it matters

Each test consumes a fresh copy of the unknown state or one use of a channel. Previous bounds for random states left a logarithmic gap in how many tests are necessary.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

The proof closes a gap in the number of binary quantum tests needed and identifies when the savings disappear. It covers random states and gates, with no limit on the cost of later computation.

A single rate closes the logarithmic gap for typical pure states, tracks its disappearance at high precision and extends to random gates under the physical channel constraint.

## Connection to the release

Permutation expansions for Haar integrals, matrix concentration, spectral truncation and binary hypothesis testing give matching upper and lower rates.

## Proof and calculations

Odd powers amplify larger Pauli signals. A cancellation among four correlated signals controls the resulting matrix error. A separate centering argument lets two hard-to-distinguish alternatives meet the channel normalization exactly.

Two calculations check a sign that reverses between random states and channels, including all 12 unordered odd quadruples through degree 12 in a commuting example. A numerical experiment compares certificates for 64 simulated gates.

[Read the argument](../../studies/pauligain/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the leading cycle budgets, finite weighted cancellation, double-factorial and fourth-power inequalities, spectral trimming on rational lists and the pair separation arithmetic.

* [Pauligain.lean](../../formal/Pauligain.lean) — `leading_defects`, `distinguished_cycle`, `tail_ratio`, `fourth_remainder`, `trim`, `separated_pair`, `weighted_scale`, `centered_four`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The targets are known Haar states or Haar gates, and only one product sign is returned per copy. The proof allows unrestricted classical computation and does not give a matching lower bound when the experimenter sees all individual qubit outcomes.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
