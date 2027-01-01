# Can a sensor send fresher news on the same battery?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#updates) · [Full paper](../../docs/papers/updates.pdf) · [Source](../../studies/updates/paper.md) · [Lean](../../formal/Updates.lean)

**178 · Wireless scheduling · Minor · 9/20** · Research draft awaiting independent review

One comparison saved 54% in the average age of the reading by alternating waits. It needs a link that flips between working and failing 90% of the time. On the four persistent links we also tried, the savings ranged from almost zero to 3.25%.

## What we found

A sensor can use a known scheduling rule even when its connection fails in bursts. For a range of transmission prices, a constant wait beats or ties every pattern of positive whole-number waits.

[Status updates without acknowledgements · Theorem 1](https://doi.org/10.5281/zenodo.25136092)

**Written proof · Numerical test**

A second computation checks the switching prices and mean cost. The optimality argument uses the channel memory and objective specified in the paper.

## Why it matters

The sensor gets no acknowledgments. The calculation identifies when it can stick to one interval without giving up freshness for the price.

**Potential impact 9/20** · Research 2/4 · Practice 2/4 · Advance 2/4 · Reach 1/4

Extends a known timing recursion to a certificate against all positive integer waits with nonnegative Markov correlation. The headline 54 percent saving uses a rapidly alternating channel outside that persistent regime.

The two-gap ordering and price interval already follow from an earlier affine recursion. The remaining result reduces Markov losses to this recursion and proves a sufficient certificate against all positive integer periods and mixtures at nonnegative correlation.

## Connection to the release

Independent. The calculation uses the Markov property, balanced schedules and discrete convexity.

## Proof and calculations

Condition on the last failure and the model reduces to an earlier scheduling formula. A separate squared-error identity shows when one constant period works against every periodic schedule.

An independent calculation recovered the same average and both price endpoints in 2,130 cases. The four examples with positive correlation are computed directly one slot at a time.

[Read the argument](../../studies/updates/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Verifies the finite-list identity for accumulated age, a residual square and inequality, and the rational identities for the displayed schedule and the order-independent channel. The infinite series and optimization proofs are in the paper.

* [Updates.lean](../../formal/Updates.lean) — `decompose`, `centering`, `residual`, `localBound`, `degeneracy`, `alternating`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

A stationary two-state channel, no feedback and periodic schedules. The certificate for all integer waits assumes nonnegative correlation. A deadline can favor a different schedule.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
