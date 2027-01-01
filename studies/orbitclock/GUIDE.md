# Can one listening station figure out a whole orbit from the changing pitch of a signal?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#orbitclock) · [Full paper](../../docs/papers/orbitclock.pdf) · [Source](../../studies/orbitclock/paper.md) · [Lean](../../formal/Orbitclock.lean)

**98 · Celestial mechanics · Significant · 13/20** · Research draft awaiting independent review

As a transmitter approaches, its signal shifts in pitch. As it recedes, the shift reverses. A single station rotating with a planet samples the motion from changing angles. We allow uncertainty in the planet’s mass, its rotation rate and the calibration of the signal.

## What we found

We show that 19 readings at almost any times can tell every eccentric orbit apart in this model, even with unknown gravity, station spin, gain and a constant frequency offset. With 18 readings that guarantee fails.

**Written proof · Examples only**

The resonant example tests a possible ambiguity. The result for almost every choice of nineteen times requires an analytic separation and dimension argument. It assumes noiseless data.

## Why it matters

Uniqueness and precision can pull apart. Halving a short observation window can make the hardest combination of parameters about 512 times harder to measure.

**Potential impact 13/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 1/4

One rotating receiver uniquely identifies an eccentric orbit despite polynomial drift, unknown scales and resonance. Sampling once per rotation generally preserves a mirror ambiguity, and continuous uniqueness gives no noise guarantee.



## Connection to the release

Independent of the math release. We use Ax’s proven functional transcendence theorem for exponentials.

## Proof and calculations

We show that two different eccentric orbits cannot produce the same continuous pitch trace. Counting the independent ways their signals can differ then bounds the number of readings needed at generically chosen times. For 18 readings we give two explicit orbits that agree at 18 times, and show that nearby lists of 18 times have such pairs too.

At an orbit with the same period as the station, we used Newton’s equation to check both local ranks exactly. We also reproduced indistinguishable signals for an equatorial station and for circular orbits.

[Read the argument](../../studies/orbitclock/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the distance elimination, pole parity, extremum and gain identities, and the resonant test geometry. The transcendence and sampling proofs are separate.

* [Orbitclock.lean](../../formal/Orbitclock.lean) — `distanceElimination`, `simplePole`, `extremumRatios`, `gainElimination`, `resonantExample`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Exact two-body motion and instantaneous Doppler data at a station away from the equator and poles. One reading per station rotation leaves a mirror-image twin of nearly every orbit, however long we listen. Noisy data need separate checks.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
