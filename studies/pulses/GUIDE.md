# When does a qubit need a fifth pulse?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#pulses) · [Full paper](../../docs/papers/pulses.pdf) · [Source](../../studies/pulses/paper/paper.tex) · [Lean](../../formal/Pulses.lean)

**15 · Quantum computing** · Research draft awaiting independent review

A pulse can turn a qubit a little too far. Repeating it can repeat the mistake. We found ways to mix short pulse sequences so the leading errors cancel on average, even when the error changes from step to step. Quarter-turns need at most four pulses. With another set of rotations, some runs have to use five.

## Why it matters

The result helps choose which tests can fit a four-pulse budget.

## Connection to the release

The result uses exact calculations on rotations and optimization. It does not assume the release.

## Proof and calculations

The proof uses weighted sequences, linear constraints and dual certificates for lower bounds.

The rational checker builds the rotations, all the relevant first derivatives and the optimization certificates. A separate simulation tests the residual under small perturbations.

[Read the argument](../../studies/pulses/paper/paper.tex) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Verifies the ideal first and second matrix moments of the quarter-turn blocks and their combined average length. Python checks the calibration derivatives and the five-pulse lower bound.

* [Pulses.lean](../../formal/Pulses.lean) — `nominal`, `shorten`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

This protects averages across many runs under the stated error model. Individual gates can still have errors. No hardware performance has been established.

Independent review of the argument, evidence and priority is pending.

[Original explainer](https://phyous.github.io/quantum-rotations/) · [Source snapshot](https://github.com/phyous/quantum-rotations/tree/ff402b7021a7e7c0e606e997f0fead7940c1050a)
