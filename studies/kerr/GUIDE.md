# How fast does an orbit lose angular momentum?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#kerr) · [Full paper](../../docs/papers/kerr.pdf) · [Source](../../studies/kerr/paper/verification.tex) · [Lean](../../studies/kerr/formal)

**154 · Gravitational waves · Minor · 9/20** · Research draft awaiting independent review

A small object circling a spinning black hole loses angular momentum to gravitational waves. Castillo and coauthors calculated ten terms of a correction for stretched orbits. Those terms and the value for a circle leave one number undetermined. Our candidate formula predicts it under a particular rule for separating powers of spin.

**Proposed formula · Partial check**

The outside radial test assumes the disputed spin selection. Direct shooting checks the physical boundary at first order. The full identification of the spin-nine term remains open. A necessary step remains open. The proposal is capped at 2/4 for Advance.

## Why it matters

A formula can tell us how this small correction changes as an orbit stretches, without having to calculate every term from scratch.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

The formula extends a published series and predicts further coefficients. Shared assumptions limit the independence of the agreement, and the weak-field effect is small. The separate high-spin rule is conditional.



## Connection to the release

The release inspired the search. Both arguments use general relativity, series expansions and separate wave calculations.

## Proof and calculations

The main paper derives the formula by averaging over the orbit. It also proposes a rule for very high powers of the spin. That rule is a separate and conditional claim, and the formula does not depend on it. Earlier derivations, interpolation bounds, and blind-test instructions accompany the paper.

A calculation at fixed spin recovered ten more coefficients through the fortieth power of eccentricity under reconstruction bounds. A new integration from the horizon tests a first derivative at eight points, including four where dropping the boundary response gives the wrong sign.

[Read the argument](../../studies/kerr/publication/README.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

The two original files check series coefficients, uniqueness within the assumed formula class and selected precession identities. The physical identification and all-order rule remain open to review.

* [Certificate.lean](../../studies/kerr/formal/Certificate.lean) — `series`, `unique`, `branchStep`, `linearShift`, `resonances`
* [Publication.lean](../../studies/kerr/formal/Publication.lean) — `b9Extension`, `angular`, `energy`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

This is a proposed formula for one term in a weak-field expansion. The boundary calculation alone cannot select spin nine or establish the infinite series. The separate high-spin rule is conditional. No detector sensitivity or new observation follows.

Independent review of the argument, evidence and priority is pending.

## Both Kerr results

1. [The proposed B9 formula](README.md#the-missing-angular-coefficient) predicts the spin-nine term as a function of orbital shape. Compare the [later forecasts](publication/forecast.json) to the [verification log](publication/tests.log).
2. [The spin-order rule](family/combined.md) predicts when the orbit’s slow turn changes the leading power. See the [earlier review](output/pdf/Kerr-review.pdf) for the development of the argument and the [latest paper](output/pdf/Kerr-verification.pdf) for the updated tests.

## An outside calculation

On December 30, Brian Jordan reported [a radial calculation and a second reconstruction](https://github.com/dexes-org/skydex/blob/9b9cd706ecd8d8ae8658e5cd13e5c663642a093a/findings/followups/kerr-flux-b9/independent-ode-check-e44-and-slow-21-branch.md) that match the B9 formula through e⁴⁴. The [published comparison table](https://github.com/dexes-org/skydex/blob/9b9cd706ecd8d8ae8658e5cd13e5c663642a093a/findings/followups/kerr-flux-b9/code/independent-ode-check-e44-and-slow-21-branch/b9.csv) agrees in all 23 positions, including e⁴² and e⁴⁴ beyond our fixed-spin test. Jordan had seen the prediction. The radial calculation assumes the continued ingoing boundary condition and the selection of explicit spin powers. The fixed-spin calculation adapts some of our wave and orbit routines. Both test the subsequent algebra. Independent verification of the full physical reduction remains open.

Our [physical boundary test](boundary.md) shoots outward from the horizon at ordinary subextremal spins. It checks a first derivative of a radial modulus at eight points. It does not extract the spin-nine coefficient. Run `uv run --python 3.12 shooting.py` here to reproduce the test.

Run `python3 scripts/kerr_followup.py` from the root. This expands equations (2)–(3), checks our frozen forecast and compares the two later terms. It does not rerun Jordan’s physical model or establish the formula to all orders.

[Original explainer](https://phyous.github.io/kerr-flux/) · [Source snapshot](https://github.com/phyous/kerr-flux/tree/834da38d4c2fb8aad06f9496041355d9424e2ea6)
