# Can a lottery beat every deterministic auction for two goods?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#lotterygap) · [Full paper](../../docs/papers/lotterygap.pdf) · [Source](../../studies/lotterygap/paper.md) · [Lean](../../formal/Lotterygap.lean)

**44 · Auction design · Significant · 14/20** · Research draft awaiting independent review

The upper bound survives mixtures of deterministic menus chosen separately against each rival. Even this wider class falls short by more than 0.00006976. At the published randomized benchmark, some allocation must be fractional on more than nine profiles per million in probability.

## What we found

Yes. With two buyers and two goods, deterministic truthful revenue is below 0.877275458. A published lottery mechanism earns at least 0.87734522167. The upper bound even allows different rules for the two buyers.

[Sun, Theorem 1 and Section 5](https://arxiv.org/abs/2612.38988v1)

**Conditional extension · Exact certificate**

The deterministic ceiling stands alone. Separation from lotteries also uses Sun’s computer-assisted lower bound, which the replay checks separately. Only the result that survives without the extra hypothesis contributes to the score.

## Why it matters

Earlier results ruled out some symmetric or price-restricted sellers. An asymmetric deterministic auction could still have matched the best randomized seller.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

The new ceiling covers every deterministic menu in a two-buyer model, including asymmetric menus. Combined with Sun’s lottery certificate it separates the two classes by a small but positive gap. Neither optimum is known.

This proves an unconditional strict advantage for lotteries in the continuous two-bidder two-good uniform benchmark, where prior work left asymmetric deterministic strategies open.

## Connection to the release

Cubic Bernstein coefficients give a rigorous upper bound throughout each simplex of prices. The ordered scan reduces it to a sequence of two-dimensional maximizations.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

## Proof and calculations

Assign each scarce good a price at every pair of reports, then maximize each buyer's payment after these charges over all menus. A polynomial bound includes every intermediate price between grid points.

Checks 576 rival cells in exact arithmetic, 840 direct menu comparisons and 2,000 polynomial coefficients. A separate replay reproduced Sun's lower bound.

[Read the argument](../../studies/lotterygap/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Proves the capacity inequality, discounted menu identity, two interpolation formulas, exact ordered scan and strict numerical gap.

* [Lotterygap.lean](../../formal/Lotterygap.lean) — `capacity`, `discount`, `edge`, `center`, `scan_exact`, `numeric_gap`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Values are additive and independent uniform on the unit interval, with unsold goods allowed. Truthfulness and participation average over the seller's randomization. The two exact optima remain unknown.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
