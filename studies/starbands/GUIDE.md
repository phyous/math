# Can we map a star’s spots when the whole star looks like a single point of light?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#starbands) · [Full paper](../../docs/papers/starbands.pdf) · [Source](../../studies/starbands/paper.md) · [Lean](../../formal/Starbands.lean)

**104 · Stellar astronomy · Significant · 13/20** · Research draft awaiting independent review

A distant star looks like a single point. A dark spot makes it dimmer as it comes into view, but several different spots can produce the same change in brightness. When the equator spins faster, each latitude leaves its own timing signal. Two colors can weight the edge of the star differently enough to separate those signals. Harmon and Crews showed in 2000 that using several filters improves spot maps. We count exactly what a single filter misses in an ideal model.

## What we found

A star’s equator can spin faster than its poles. For the linear law of dimming at a star’s edge, we count the spot patterns that stay hidden in one color even as the surface shifts. In theory, two suitable filters reveal every pattern that varies with longitude.

**Written proof · Partial check**

Exact counts check a finite set of map degrees. The visibility proof assumes known response laws and steady shear. An identifiable mode can still be poorly conditioned.

## Why it matters

A small change in how brightness fades at the edge of a star can decide whether an entire pattern is visible. The result tells us when a second color adds information and when that information may be too faint to measure.

**Potential impact 13/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 1/4

Two filters recover all longitude-dependent modes hidden by a single linear limb law even with overlapping bands. The model assumes a finite map, known response and steady shear, with poor conditioning in some modes.



## Connection to the release

Independent of the math release. The idea of combining filters comes from Harmon and Crews (2000) and Roettenbacher and colleagues (2011). We use the latitude dependence of stellar rotation, polynomial identities and a grazing-angle expansion.

## Proof and calculations

We work from the fastest variations down. In one color, we can write down the patterns that cancel on opposite sides of the equator. A second filter breaks that cancellation. Some more detailed models of fading at the edge also break it with one filter.

We counted the missing patterns exactly for maps through degree 22. At 36 sampled latitudes, a hidden pattern gave a signal smaller than 0.000000000000003 in model units. In the second filter it reached 0.032.

[Read the argument](../../studies/starbands/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the two-filter separation, a hidden degree-six pattern, the real mode count and the inclination identity. The integral and singularity proofs are separate.

* [Starbands.lean](../../formal/Starbands.lean) — `twoFilters`, `degreeSix`, `countReal`, `recoverTilt`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

A spherical star with a finite map carried by steady differential rotation. The count belongs to the linear law. With a standard quadratic law nothing is hidden through degree 8 and the first hidden pair is at degree 9. The filters must share a calibrated map. Latitude-only patterns stay constant in time. No inference about the resolution of real observations.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
