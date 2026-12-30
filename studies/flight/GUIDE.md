# How long does a particle remember where it started?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#flight) · [Full paper](../../docs/papers/flight.pdf) · [Source](../../studies/flight/paper/paper.tex) · [Lean](../../formal/Flight.lean)

**17 · Statistical physics** · Research draft awaiting independent review

Imagine a particle moving on a curved surface and occasionally picking a new direction. If very long straight runs are common enough, the cloud spreads almost as fast as geometry allows. We worked out how much time the turns add, including the point where the pattern changes.

## Why it matters

The delay tells researchers when a snapshot of a simulation can still reveal the starting point.

## Connection to the release

Selberg’s proposed bound rules out slow patterns on these surfaces. We use it to predict the whole transition as the surfaces grow.

**[Selberg’s eigenvalue conjecture](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L30998-L31006)**

We use the lower bound of one quarter for certain waves on curved surfaces. Along with a separate check of the rest of the spectrum, this lets us relate distance traveled on the infinite plane to spreading on the finite surface.

[Full source map](../source/APPLICATIONS.md#flight) · [What the statement audit checks](../source/README.md)

## Proof and calculations

The proof separates the distance covered on the plane from spreading on the finite surface.

We checked for a misleading shortcut. In one simulated surface, a coarse map looked nearly uniform while 1 in 5 particles still hadn’t turned. The proof keeps that group separate.

[Read the argument](../../studies/flight/note.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the step and angular identities and bounds a product of loss factors. The probability limits and spectral assumptions are separate.

* [Flight.lean](../../formal/Flight.lean) — `step`, `angular`, `envelope`, `bounds`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The model assumes uniform random turns and constant speed. It covers positions on special curved surfaces. Ordinary flat boxes behave differently.

Independent review of the argument, evidence and priority is pending.
