# Can two planets look the same but absorb different amounts of sunlight?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#albedo) · [Full paper](../../docs/papers/albedo.pdf) · [Source](../../studies/albedo/paper.md) · [Lean](../../formal/Albedo.lean)

**108 · Planetary science · Significant · 13/20** · Research draft awaiting independent review

An equatorial patch faces us more directly than one near a pole. We can swap heat between latitudes and adjust how much light the patches reflect. All the colors and brightnesses still match from our viewing angle, while the planets absorb different amounts of energy. The 2013 example had a gap of 5 points. The limit lies between 12.991 and 12.998 points. With only reflected light and total heat it would be 13.37, so a complete heat spectrum helps by only about 0.4 points.

## What we found

A planet’s reflected light can misstate how much sunlight it absorbs, as Cowan, Fuentes and Haggard showed in 2013. We find the largest possible error in an ideal model, even with the full heat spectrum at every phase. It is just under 13 percentage points.

**Written proof · Partial check**

Finite rearrangements check the extremal maps. The sharp ambiguity also needs the analysis of all latitudes and the ideal reradiation model.

## Why it matters

The data can leave the locations of hot patches uncertain. These pairs let researchers test how much a planet’s estimated energy budget depends on assumptions about its poles and equator.

**Potential impact 13/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 1/4

An almost 13-point planetary albedo ambiguity survives all thermal spectra, improving the older reflected-light example to a sharp limit. The model assumes edge-on synchronous rotation and local heat balance.



## Connection to the release

Independent of the math release. We use thermal spectral moments, rearrangement and interval bounds.

## Proof and calculations

The spectrum fixes a distribution of temperatures at each dayside longitude, with no latitude labels. A rearrangement inequality bounds how much latitude swaps can change absorption. Two explicit maps attain the bound. A shorter argument gives the limit without spectra.

All 40,320 permutations of eight latitude ranks reproduce the small-grid optimum. Exact bounds enclose the continuous optimum. A second pair that reflects between 10% and 90% locally still differs by more than nine percentage points.

[Read the argument](../../studies/albedo/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the rational heat constraint and the algebra of the rank swap, energy change and bounded-albedo cost. The spectrum argument, extremal proof and numerical enclosure are separate.

* [Albedo.lean](../../formal/Albedo.lean) — `cap`, `uncross`, `swaps`, `concavity`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

An edge-on, tidally locked sphere with diffuse reflection, local blackbody reradiation and a dark nightside. The number is a worst-case gap across maps. Eclipses and atmospheric heat transport are excluded.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
