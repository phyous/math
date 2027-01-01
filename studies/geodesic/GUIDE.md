# Does a bigger world take longer to mix?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#geodesic) · [Full paper](../../docs/papers/geodesic.pdf) · [Source](../../studies/geodesic/paper/paper.tex) · [Lean](../../formal/Geodesic.lean)

**53 · Geometry · Significant · 14/20** · Research draft awaiting independent review

Start in a small patch of a curved space and travel straight ahead in a random direction. Could someone guess where you started by looking at your position later? In the spaces we studied, that clue lasts longer as the space gets bigger. Once it starts to disappear, it can fade just as quickly. Bordenave and Mathien proved this for one fixed space. For typical surfaces they allowed a change that slowly takes longer as the surface grows. We remove that growth.

**Written proof · No numerical test**

The replay typesets the argument. Lean checks the time balance and a sum. The transition window depends on analytic spectral estimates and the distribution of starting patches.

## Why it matters

It tells a simulation team when to start recording and how long to watch.

**Potential impact 14/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 2/4

The bounded mixing window removes a growing loss on typical random surfaces for most starting centers. The unconditional three-dimensional example needs shrinking launch patches.



## Connection to the release

The surface result uses theorems about random surfaces by Hide, Macera and Thomas and by Monk. The three-dimensional example uses earlier spectral results for a specific family. The new release is unnecessary.

## Proof and calculations

The main paper gives two proofs for different geometric conditions. An appendix treats other dimensions, including surfaces.

The paper bounds how much of the space is initially reachable, then controls slow wave patterns that could keep a trace of the starting patch. The compact arithmetic example uses a specified shrinking starting radius.

[Read the argument](../../studies/geodesic/paper/paper.tex) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the balance at the proposed transition time and bounds the dyadic sum. The spectral estimates in the paper are analytic inputs.

* [Geodesic.lean](../../formal/Geodesic.lean) — `balance`, `geometric`, `bounded`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

This concerns the distribution of possible positions and a patch of positive radius. A point source has different behavior. The surface result covers most random surfaces and most starting points on them. In the three-dimensional family a starting patch of fixed size is not covered. The width depends on the accuracy requested.

Independent review of the argument, evidence and priority is pending.

[Original explainer](https://phyous.github.io/geodesic-spreading/) · [Source snapshot](https://github.com/phyous/geodesic-spreading/tree/ae4eba2f3f7cf127f8da212a9b139fbffebdbb1b)
