# How much extra energy could shrink three cosmic rulers?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#horizons) · [Full paper](../../docs/papers/horizons.pdf) · [Source](../../studies/horizons/paper.md) · [Lean](../../formal/Horizons.lean)

**105 · Cosmology · Minor · 11/20** · Research draft awaiting independent review

The early universe left patterns whose sizes help us work out how fast it grew. A faster expansion can shrink these patterns. We tried to shrink three together while adding as little energy as possible when the universe became transparent. With the number of free electrons held fixed, at least 22.3% of the total energy must be new. When the electrons respond to the faster expansion, a model with 14.35% does the job. Knox and Millea described this response in 2019 without calculating it. Davide Pedrotti’s lower bound of about 15% extra expansion leaves it out.

## What we found

Pedrotti argued in 2026 that shrinking three early-universe lengths by 7% takes expansion about 15% faster when the universe became transparent. When we let the gas react, an example needs only 8.05% there. Its extra expansion peaks earlier, at 24%.

**Numerical study · Model simulation**

Repeated integrations at finer resolutions meet the three selected targets. The example fails an independent angular test. A separate analytic bound freezes ionization.

## Why it matters

A common simplification can rule out expansion histories too early. A published lower bound does not survive the fuller calculation. We also checked what a telescope would see. This example fails the observed angular size test and leaves the Hubble tension unresolved.

**Potential impact 11/20** · Research 2/4 · Practice 2/4 · Advance 3/4 · Reach 1/4

An expansion increase of 8.05% meets three length targets when ionization responds, undermining a proposed 15% minimum. The example fails a measured angle test and cannot serve as a cosmological fit.



## Connection to the release

Independent of the math release. We use conservation laws, integral comparison and numerical cosmology.

## Proof and calculations

When the fraction of free electrons is held fixed, any competing history below the proposed minimum can cross the reference history at most once. It cannot then match both weighted averages. We repeated the calculation with a model that lets electrons bind to atoms as expansion changes.

CAMB calculations at three table resolutions match all three target reductions to within one part in a million. In that example the predicted angle of the sound pattern is 6.95% too small compared with the reference. The example fails that extra test.

[Read the argument](../../studies/horizons/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Proves the weighted single-crossing comparison for finite rational sums and checks the squared-length identity. The continuum proof and CAMB calculations are separate.

* [Horizons.lean](../../formal/Horizons.lean) — `wedge`, `singleCross`, `strictBound`, `target`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The sharp 22.3% bound is conditional on frozen ionization and a conserved component with bounded pressure. The lower-share example uses CAMB background calculations, and we prove no minimum for it. Neither value is a measurement or a fit to the sky.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
