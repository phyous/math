# Can two paths of background sources reveal a whole map of hidden mass?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#lensmap) · [Full paper](../../docs/papers/lensmap.pdf) · [Source](../../studies/lensmap/paper.md) · [Lean](../../formal/Lensmap.lean)

**105 · Gravitational lensing · Significant · 13/20** · Research draft awaiting independent review

Gravity makes different parts of a wave arrive at different times. Suppose we know the exact wave signal as a background source travels along two parallel paths. We found that we can recover the mass in front of it if the graph of travel time across those paths bends like a bowl, even with a flat bottom. Jun Tsuzurugi proved in November 2026 that without such a condition two different maps can give identical signals along any finite set of straight paths. The EDGE-Public collection proves this too, and Lin Tao has it for paths through one point. We add the two-path result and pairs whose matter is spread as thinly, and whose downward bend is as slight, as we like.

## What we found

We prove that two parallel paths pin down a lens’s mass map if travel time curves upward across them. Tsuzurugi showed that different maps can agree along any finite set of straight paths. We show this even for very thin matter with only a tiny downward bend.

**Written proof · Examples only**

The examples show how uniqueness can fail near the convexity boundary. The positive theorem assumes continuous calibrated data at every frequency.

## Why it matters

A cap on the amount of matter per square mile can still miss this ambiguity. A reconstruction also needs to account for how gravity stretches the wave in different directions.

**Potential impact 13/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 1/4

Two parallel tracks identify a lens under transverse convexity, and arbitrarily small curvature violations can destroy uniqueness. The theorem needs calibrated diffraction data at every frequency.



## Connection to the release

Independent of the math release. We use travel-time distributions, exterior expansions and a refinement of an earlier switching construction.

## Proof and calculations

On each slice the observations give the widths of bands of equal or shorter travel time. Changing the mass while keeping those widths would force the same line segment to have two different slopes. We also constructed pairs of lenses with tiny downward bends where the two maps really are different.

We checked the earlier switching construction and extended it to very low surface density with controlled bending. A mirror argument from Tsuzurugi's paper shows that two paths at right angles are not enough, even for a true bowl. We also found a false match using just seven samples, a warning that the positive result assumes continuous data.

[Read the argument](../../studies/lensmap/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Verifies the conflicting secant and exterior coefficient equations, the flat-direction matrix identity, the alternating cancellation and numerical margins. The analytic proofs are separate.

* [Lensmap.lean](../../formal/Lensmap.lean) — `switchFormula`, `vanishes`, `margins`, `commonSecant`, `exterior`, `flatDirection`, `transitionBounds`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Ideal calibrated signals at every frequency and one source distance. The ambiguous examples can require enormous lenses. We give no noise guarantee or estimate of how often the ambiguity occurs.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
