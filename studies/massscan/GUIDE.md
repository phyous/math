# Could one beam of neutrinos tell us where the rock changes beneath our feet?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#massscan) · [Full paper](../../docs/papers/massscan.pdf) · [Source](../../studies/massscan/paper.md) · [Lean](../../formal/Massscan.lean)

**98 · Neutrino tomography** · Research draft awaiting independent review

Imagine listening for several echoes that overlap. The nearest change in density always contributes at the lowest remaining frequency. We use it to work out the size of that change, remove its contributions at every frequency, then move to the next layer.

## What we found

In an ideal model one neutrino spectrum reveals the order and density of a bounded number of layers. Even layers that leave the same frequency in the signal can be separated. A limited energy range can hide large changes in thin layers.

## Why it matters

This separates a limit of the measurement from a flaw in the reconstruction. In a three-layer example, halving the width of the region where the profiles differ cuts the signal difference about sixteenfold.

## Connection to the release

Independent of the math release. The proof uses unitary evolution, Fourier analysis and an antipodal argument adapted from Zhang and Cui.

## Proof and calculations

We derive the signal from the exact evolution through the layers. We rule out a complete loss of sensitivity as layers shrink by magnifying the narrowest relevant features. Two carefully matched profiles show what can go wrong over a finite energy window.

A separate three-state calculation recovered the heights of three layers within 0.00002 in model units, despite two exact frequency overlaps. We also checked the rapid loss of contrast in a limited energy window.

[Read the argument](../../studies/massscan/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the layer sum, removal of a known frequency collision, the parity bound on expansion order and example constants. The analytic estimates are separate.

* [Massscan.lean](../../formal/Massscan.lean) — `telescope`, `isolate`, `degreeBound`, `examples`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

One known incoming mass state, coherent propagation, fixed mixing and a bounded count of constant layers. Stable recovery uses the entire positive inverse-energy axis. We make no detector sensitivity claim.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
