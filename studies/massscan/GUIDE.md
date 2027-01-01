# Could one beam of neutrinos tell us where the rock changes beneath our feet?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#massscan) · [Full paper](../../docs/papers/massscan.pdf) · [Source](../../studies/massscan/paper.md) · [Lean](../../formal/Massscan.lean)

**106 · Neutrino tomography · Significant · 13/20** · Research draft awaiting independent review

Imagine listening for several echoes that overlap. The nearest change in density always contributes at the lowest remaining frequency. We use it to work out the size of that change, remove its contributions at every frequency, then move to the next layer. With three or more neutrino masses the method needs two conditions. The mass gaps from the incoming state must all differ, and one detector coefficient must not cancel to zero.

## What we found

In an ideal model with distinct mass gaps, one neutrino spectrum fixes the order and density of a bounded number of layers. Stable recovery needs signals down to arbitrarily low energies. A limited energy range can hide large changes in thin layers.

**Written proof · Examples only**

A synthetic spectrum checks reconstruction in a small layered model. The stability theorem needs all energies and specified mixing. Finite-band measurements can be poorly conditioned.

## Why it matters

This separates a limit of the measurement from a flaw in the reconstruction. In a three-layer example, halving the width of the region where the profiles differ cuts the signal difference about sixteenfold.

**Potential impact 13/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 1/4

An all-energy stability theorem tolerates arbitrarily thin layers, but even 17 layers impose a severe finite-band sensitivity limit. Coherent mass input, an ideal flavor probability and a layer cap are required.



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

One known incoming mass state, coherent propagation, fixed mixing and a bounded count of constant layers. Mass gaps must be distinct and a detector coefficient nonzero. Both hold automatically for two masses. Stable recovery uses the entire positive inverse-energy axis, which means arbitrarily low energies, and we do not compute its constants. We make no detector sensitivity claim.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
