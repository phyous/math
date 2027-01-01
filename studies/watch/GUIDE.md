# Can a quantum particle hide forever from a moving detector?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#watch) · [Full paper](../../docs/papers/watch.pdf) · [Source](../../studies/watch/paper.md) · [Lean](../../formal/Watch.lean)

**166 · Quantum dynamics · Minor · 9/20** · Research draft awaiting independent review

In a quantum model a particle can spread out in a wave and still have exactly zero chance of appearing in certain places. We designed the shortest repeating routes that leave it nowhere to hide, even when a different check fails on each trip. On even grids, entire waves can fit along individual diagonals. There Ruge Lin had already shown on 3 December 2026 that 2n − 2 fixed detectors are needed and enough. We add connected routes, odd grids and skipped checks. On a 100-by-100 grid the shortest reliable loop with a skipped check takes 200 steps. On odd grids of side seven or more it takes only ten steps, but those ten steps must be repeated many times. On a 101-by-101 grid the ten-step loop needs more than 39 million steps on average from a random site.

## What we found

On a 99-by-99 wraparound grid, repeating one ten-step loop detects a quantum particle in the end from every starting state, even if one check is skipped on each pass. The wait can be very long. From a random site it averages more than 30 million steps.

**Written proof · Exact certificate**

Exact rank tests check the wave restrictions for the stated loop and grid. The conclusion uses the ideal projective detection rule and timing.

## Why it matters

The result tells experiment designers when a short scan can rule out a permanently hidden state. It also shows that ruling one out is not the same as finding the particle soon.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

Optimal tours handle changing missed tests and can take only ten ticks on large odd squares. This guarantees eventual detection under nonresonant sampling, with possible waits of millions of ticks.

The guarantee is eventual detection in a precisely timed ideal model. The waiting time can be very large, limiting the operational benefit.

## Connection to the release

Independent. We used spectral analysis of quantum walks, finite Fourier sums and elementary algebra.

## Proof and calculations

A product of amplitudes rules out hiding under changing omissions. On even grids each diagonal requires visits. On odd grids a short ladder samples entire rows of every possible wave pattern. Separate arguments cover the smallest grids.

The code checked 10,328 restrictions on the possible waves. A timing control breaks the guarantee by making different waves look identical. For the waiting time we wrote down a wave that the ten-step loop almost never sees and bounded how fast repeated checks can catch it.

[Read the argument](../../studies/watch/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the odd-spectrum identity, recurrence and counting arguments. The changing-loss proof and rank certificates are separate.

* [Watch.lean](../../formal/Watch.lean) — `oddSpectrum`, `recurrence`, `strip`, `fourLower`, `twoRows`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

This is a coherent hopping model with precise, nonresonant timing. Ten steps describe one pass of a repeating loop, and detection is only eventual. Any loop of a fixed length has an average wait that grows at least like the eighth power of the side of the grid.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
