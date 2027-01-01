# Can 993 routers stay four hops apart after losing half their links?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#polarfly) · [Full paper](../../docs/papers/polarfly.pdf) · [Source](../../studies/polarfly/paper.md) · [Lean](../../formal/Polarfly.lean)

**166 · Computer networks · Minor · 9/20** · Research draft awaiting independent review

Picture a machine with 993 routers, each directly wired to just 31 or 32 others. We asked whether all 492,528 pairs can still reach each other in four cable crossings. We accounted for routes that fail together because they use a common cable.

## What we found

If each cable fails independently with 55% probability, the chance every pair in a 993-router PolarFly network still connects within four steps is at least 97.30%. Simulations put it near 98.5%.

[Bollobás · random graph diameter](https://doi.org/10.1090/S0002-9947-1981-0621971-7)

**Written proof · Partial check**

Exact small networks test the counting method. The large network estimate requires independent link failures under the specified model.

## Why it matters

A network designer gets a guaranteed probability for the entire layout. Counting backup routes alone can be misleading because several routes can depend on the same first cable.

**Potential impact 9/20** · Research 2/4 · Practice 2/4 · Advance 2/4 · Reach 1/4

A whole-network guarantee of 97.3% replaces one selected failure trajectory. The figure covers a single 993-router layout at 55% independent link loss. It gives no throughput guarantee under correlated outages.

The finite reliability bound is for one layout under specified failure laws. The limiting threshold and Poisson count follow the template of Bollobás’s 1981 diameter theorem.

## Connection to the release

The finite proof uses projective geometry and disjoint sets of cables. The large-network result follows the diameter argument of Bollobás from 1981.

## Proof and calculations

Count the chance of very low degree once for the entire network. For the remaining pairs, keep routes whose interior cables do not overlap. With a fixed number of outages the surviving cables are sampled without replacement.

Checks 344,904 small cases and 1,950 exact comparisons for the fixed number of surviving cables. Two simulations with 20,000 trials each illustrate how conservative the bounds are.

[Read the argument](../../studies/polarfly/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Verifies the pair-count total and the finite sum giving less than 6.7% failure probability by integer arithmetic. The graph proof, probability inequalities and large-system limit are in the paper.

* [Polarfly.lean](../../formal/Polarfly.lean) — `census`, `certificate`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The calculation covers the unexpanded 993-router PolarFly graph and independent link failures. Shared outages can destroy the guarantee. The result concerns path length, with no claim about throughput or congestion.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
