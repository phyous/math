# Can one listening station figure out a whole orbit from the changing pitch of a signal?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#orbitclock) · [Full paper](../../docs/papers/orbitclock.pdf) · [Source](../../studies/orbitclock/paper.md) · [Lean](../../formal/Orbitclock.lean)

**97 · Celestial mechanics** · Research draft awaiting independent review

As a transmitter approaches, its signal shifts in pitch. As it recedes, the shift reverses. A single station rotating with a planet samples the motion from changing angles. We allow uncertainty in the planet’s mass, its rotation rate and the calibration of the signal.

## What we found

We show that 19 readings at almost any choice of times can distinguish every eccentric orbit in this model, even with unknown gravity, station spin, gain and a constant frequency offset.

## Why it matters

Uniqueness and precision can pull apart. Halving a short observation window can make the hardest combination of parameters about 512 times harder to measure.

## Connection to the release

Independent of the math release. We use Ax’s proven functional transcendence theorem for exponentials.

## Proof and calculations

We show that two different eccentric orbits cannot produce the same continuous pitch trace. Counting the independent ways their signals can differ then bounds the number of readings needed at generically chosen times.

At an orbit with the same period as the station, we used Newton’s equation to check both local ranks exactly. We also reproduced indistinguishable signals for an equatorial station and for circular orbits.

[Read the argument](../../studies/orbitclock/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the distance elimination, pole parity, extremum and gain identities, and the resonant test geometry. The transcendence and sampling proofs are separate.

* [Orbitclock.lean](../../formal/Orbitclock.lean) — `distanceElimination`, `simplePole`, `extremumRatios`, `gainElimination`, `resonantExample`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Exact two-body motion and instantaneous Doppler data at a station away from the equator and poles. The 19-reading bound is sufficient. Regular cadences and noisy data need separate checks.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
