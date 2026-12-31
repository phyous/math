# Can 993 routers stay four hops apart after losing half their links?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#polarfly) · [Full paper](../../docs/papers/polarfly.pdf) · [Source](../../studies/polarfly/paper.md) · [Lean](../../formal/Polarfly.lean)

**26 · Computer networks** · Research draft awaiting independent review

Picture a machine with 993 routers, each directly wired to just 31 or 32 others. We asked whether all 492,528 pairs can still reach each other in four cable crossings. We accounted for routes that fail together because they use a common cable.

## What we found

If every cable independently has a 55% chance of failing, we proved a better than 93.3% chance that every pair of routers in this network can still communicate in four steps or fewer. At 52% failure, the guarantee rises above 99.5%.

## Why it matters

A network designer gets a guaranteed probability for the entire layout. Counting backup routes alone can be misleading because several routes can depend on the same first cable.

## Connection to the release

Independent. The design uses projective geometry. The probability bound uses matching and correlation inequalities.

## Proof and calculations

The geometry supplies matchings of backup routes for each pair. Conditioning on the first and last links exposes independent middle links. A sum of exact rational bounds then covers the entire machine. The paper treats the large-network limit separately.

The pair census covers 492,528 pairs. We checked every one of 512 link patterns on the smallest graph and compared the exact rational calculation with the integer certificate in Lean.

[Read the argument](../../studies/polarfly/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Verifies the pair-count total and the finite sum giving less than 6.7% failure probability by integer arithmetic. The graph proof, probability inequalities and large-system limit are in the paper.

* [Polarfly.lean](../../formal/Polarfly.lean) — `census`, `certificate`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The calculation covers the unexpanded 993-router PolarFly graph and independent link failures. Shared outages can destroy the guarantee. The result concerns path length, with no claim about throughput or congestion.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
