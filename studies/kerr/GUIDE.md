# How fast does an orbit lose angular momentum?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#kerr) · [Full paper](../../docs/papers/kerr.pdf) · [Source](../../studies/kerr/paper/verification.tex) · [Lean](../../studies/kerr/formal)

**115 · Gravitational waves · Significant · 13/20** · Research draft awaiting independent review

A small object circling a spinning black hole loses angular momentum as it sends out gravitational waves. Castillo and coauthors calculated the first ten numbers in one part of that prediction and expected a formula behind them. The formula contains twelve unknown numbers. Their series, with the zero for a circular orbit, gives eleven conditions. We derived all twelve from the motion itself. The result matches their ten numbers and predicts what comes next.

## Why it matters

A formula can tell us how this small correction changes as an orbit stretches, without having to calculate every term from scratch.

**Potential impact 13/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 1/4

A proposed spin correction predicts previously missing coefficients. A follow-up calculation matched all 23 terms, including two beyond our test. The formula for the full series is still a conjecture, and this weak-field effect is tiny.



## Connection to the release

The release inspired the search. Both arguments use general relativity, series expansions and separate wave calculations.

## Proof and calculations

The main paper derives the formula by averaging over the orbit. It also proposes a rule for very high powers of the spin. That rule is a separate and conditional claim, and the formula does not depend on it. Earlier derivations, interpolation bounds, and blind-test instructions accompany the paper.

A separate calculation at fixed black-hole spin agreed with ten further coefficients through the fortieth power of eccentricity, subject to the stated reconstruction bounds.

[Read the argument](../../studies/kerr/publication/README.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

The two original files check series coefficients, uniqueness within the assumed formula class and selected precession identities. The physical identification and all-order rule remain open to review.

* [Certificate.lean](../../studies/kerr/formal/Certificate.lean) — `series`, `unique`, `branchStep`, `linearShift`, `resonances`
* [Publication.lean](../../studies/kerr/formal/Publication.lean) — `b9Extension`, `angular`, `energy`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

This concerns a particular term for eccentric equatorial orbits. Both methods use the same physics. The separate rule for high spin powers rests on assumptions and was checked at finitely many powers. It is a classical calculation with no claim of a new observation or a complete model of a merger.

Independent review of the argument, evidence and priority is pending.

## Both Kerr results

1. [The proposed B9 formula](README.md#the-missing-angular-coefficient) predicts the spin-nine term as a function of orbital shape. Compare the [later forecasts](publication/forecast.json) to the [verification log](publication/tests.log).
2. [The spin-order rule](family/combined.md) predicts when the orbit’s slow turn changes the leading power. See the [earlier review](output/pdf/Kerr-review.pdf) for the development of the argument and the [latest paper](output/pdf/Kerr-verification.pdf) for the updated tests.

## An outside calculation

On December 30, Brian Jordan reported [a radial calculation and a second reconstruction](https://github.com/dexes-org/skydex/blob/9b9cd706ecd8d8ae8658e5cd13e5c663642a093a/findings/followups/kerr-flux-b9/independent-ode-check-e44-and-slow-21-branch.md) that match the B9 formula through e⁴⁴. The [published comparison table](https://github.com/dexes-org/skydex/blob/9b9cd706ecd8d8ae8658e5cd13e5c663642a093a/findings/followups/kerr-flux-b9/code/independent-ode-check-e44-and-slow-21-branch/b9.csv) agrees in all 23 positions, including e⁴² and e⁴⁴ beyond our fixed-spin test. Jordan had seen the prediction and adapted some of our routines for one calculation. The blind test remains open.

Run `python3 scripts/kerr_followup.py` from the root. This expands equations (2)–(3), checks our frozen forecast and compares the two later terms. It does not rerun Jordan’s physical model or establish the formula to all orders.

[Original explainer](https://phyous.github.io/kerr-flux/) · [Source snapshot](https://github.com/phyous/kerr-flux/tree/834da38d4c2fb8aad06f9496041355d9424e2ea6)
