# How long does a particle remember where it started?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#flight) · [Full paper](../../docs/papers/flight.pdf) · [Source](../../studies/flight/paper/paper.tex) · [Lean](../../formal/Flight.lean)

**177 · Statistical physics · Minor · 9/20** · Research draft awaiting independent review

Imagine a particle moving on a curved surface and occasionally picking a new direction. If very long straight runs are common enough, the cloud spreads almost as fast as geometry allows. We worked out how much time the turns add, including the point where the pattern changes.

[Golubev and Kamber · Theorem 1.2](https://arxiv.org/abs/1712.10149)

**Conditional extension · Model simulation**

The simulation illustrates how coarse bins hide slow mixing. The bound for a wider class requires an additional spectral estimate. Only the result that survives without the extra hypothesis contributes to the score.

## Why it matters

The delay tells researchers when a snapshot of a simulation can still reveal the starting point.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

Combining a known drift law with random turns gives five profiles for when a cloud of particles spreads. They offer a benchmark on specially chosen curved surfaces with uniform turns.

Golubev and Kamber already supply the mean drift for a fixed step. This paper combines it with the random number of turns to give five position profiles on the physical clock, including the two borderline exponents.

## Connection to the release

The spectral conjecture in gln gives a general upper bound. At the specified starting points a direct overlap count gives the same limiting profiles using Selberg’s proved bound.

**[Selberg’s eigenvalue conjecture](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L30998-L31006)**

The broader argument uses a spectral lower bound of one quarter for nonconstant modes. In the stated prime-level starting regions we can instead use the known bound of three sixteenths.

[Full source map](../source/APPLICATIONS.md#flight) · [What the statement audit checks](../source/README.md)

## Proof and calculations

Golubev and Kamber’s drift gives the mean loss per turn. Counting turns by elapsed time gives the five limits. A separate estimate on overlapping disks removes the need for the conjecture at the stated centers.

We checked for a misleading shortcut. In one simulated surface, a coarse map looked nearly uniform while 1 in 5 particles still hadn’t turned. The proof keeps that group separate.

[Read the argument](../../studies/flight/note.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the step and angular identities and bounds a product of loss factors. The probability limits and spectral assumptions are separate.

* [Flight.lean](../../formal/Flight.lean) — `step`, `angular`, `envelope`, `bounds`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The model assumes uniform random turns and constant speed. It covers positions on special curved surfaces. Ordinary flat boxes behave differently.

Independent review of the argument, evidence and priority is pending.
