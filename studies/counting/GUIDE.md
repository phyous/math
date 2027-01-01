# When do fluctuations live only at the two ends of a chain?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#counting) · [Full paper](../../docs/papers/counting.pdf) · [Source](../../studies/counting/paper.md) · [Lean](../../formal/Counting.lean)

**01 · Quantum statistical mechanics · Significant · 17/20** · Research draft awaiting independent review

When the bulk variance vanishes, the measured interval behaves in the limit like the sum of two independent boundary measurements. If the local terms commute, their distributions are mirror images. Overlapping terms that do not commute can break this symmetry.

## What we found

With a unique, uniformly gapped ground state on large rings, the logarithm of the moment generating function splits into a term proportional to length and a boundary correction, with exponentially small error near zero. The variance per site vanishes exactly when the ground state is stationary under the measured interaction.

[Li and Zou, agreement across sizes and doubled preparation](https://arxiv.org/abs/2611.06528)

**Written proof · Partial check**

Checks cumulants and measurements exactly in three solvable examples, including the first order at which a connected contribution wraps around a ring. The uniform estimates and boundary laws require the proof.

## Why it matters

Small samples can show large fluctuations at the ends. Separating their contribution helps distinguish a boundary signal from noise that grows with the size of the system.

**Potential impact 17/20** · Research 4/4 · Practice 2/4 · Advance 3/4 · Reach 3/4

Proves an analytic boundary expansion for interacting chains beyond finite matrix product descriptions, and connects failure of extensive variance to stationarity. Its direct use requires a gapped reference and control near zero.

Proves an analytic boundary expansion for interacting chains beyond finite matrix product descriptions, and connects failure of extensive variance to stationarity. Its direct use requires a gapped reference and control near zero.

## Connection to the release

We use Li and Zou’s preparation of a doubled spin chain to reduce the calculation to an expansion in connected intervals. Earlier work obtained bulk and boundary factors for matrix product states.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

[Search record, objection and recheck](audit.json)

## Proof and calculations

Group the ordered terms in a single exponential by their overlapping supports. A convergent series controls both endpoints and excludes distant contributions. When the bulk variance vanishes, the sum reduces in the ground state to two localized boundary terms.

Exact calculations compare 204 cumulants, 168 edge moments and 75 pairs of line and ring measurements. Further tests change the signs, coefficients and boundaries.

[Read the argument](../../studies/counting/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

StudyCounting.unique_start proves uniqueness of the starting point of a short interval on a ring. Bulk and surface reconstruction are checked for integer sequences. The analytic bounds and quantum operator identities use the written argument.

* [Counting.lean](../../formal/Counting.lean) — `short_arc`, `wrap_lift`, `unique_start`, `bulk`, `surface`, `reconstruct`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The uniform analytic statement holds near zero. It requires a fixed local measurement and a uniform gap on sufficiently large periodic chains. It gives no general control of large tilts.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
