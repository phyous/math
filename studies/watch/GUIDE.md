# Can a quantum particle hide forever from a moving detector?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#watch) · [Full paper](../../docs/papers/watch.pdf) · [Source](../../studies/watch/paper.md) · [Lean](../../formal/Watch.lean)

**50 · Quantum dynamics** · Research draft awaiting independent review

In a quantum model a particle can spread out in a wave and still have exactly zero chance of appearing in certain places. We designed the shortest repeating routes that leave it nowhere to hide, even when a different check fails on each trip. On even grids, entire waves can fit along individual diagonals.

## What we found

On a 99-by-99 wraparound grid a ten-step loop is enough to detect every starting state eventually, even if one check is skipped on each pass. On a 100-by-100 grid the shortest reliable loop takes 200 steps. Interference creates invisible diagonals on even grids.

## Why it matters

The result tells experiment designers when a short scan can rule out a permanently hidden state. It also shows how the choice of timing can defeat a good scan.

## Connection to the release

Independent. We used spectral analysis of quantum walks, finite Fourier sums and elementary algebra.

## Proof and calculations

A product of amplitudes rules out hiding under changing omissions. On even grids each diagonal requires visits. On odd grids a short ladder samples entire rows of every possible wave pattern. Separate arguments cover the smallest grids.

The code checked 10,328 restrictions on the possible waves. A timing control breaks the guarantee by making different waves look identical. The proof gives eventual detection and leaves open how quickly it happens on a large grid.

[Read the argument](../../studies/watch/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the odd-spectrum identity, recurrence and counting arguments. The changing-loss proof and rank certificates are separate.

* [Watch.lean](../../formal/Watch.lean) — `oddSpectrum`, `recurrence`, `strip`, `fourLower`, `twoRows`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

This is a coherent hopping model with precise, nonresonant timing. Ten steps describe one repeating loop. Many loops may be needed before detection.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
