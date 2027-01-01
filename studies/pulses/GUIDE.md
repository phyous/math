# What if a qubit remembers the previous pulse?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#pulses) · [Full paper](../../docs/papers/pulses.pdf) · [Source](../../studies/pulses/paper/paper.tex) · [Lean](../../formal/Pulses.lean)

**150 · Quantum computing · Minor · 9/20** · Research draft awaiting independent review

The mix of sequences cancels the leading calibration bias in the statistics of a random rotation. In the quarter-turn model, every extra command of memory adds one pulse to the smallest worst-case budget. For the other six rotations, called V, the first step from no memory to one raises the budget from five to six.

[McKay et al. · virtual phases](https://arxiv.org/abs/1612.00858)

**Written proof · Partial check**

Enumeration and symbolic checks cover finite command strings. The claimed saving counts pulses under a specified dependence of the error on command position.

## Why it matters

The same kind of calibration test can have very different costs depending on which errors persist from one command to the next.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

Each extra remembered command adds one charged quarter-turn to the minimum worst-case randomized test. Perfect free phase changes alter the count. The cancellation is statistical and lacks hardware validation.

The optimum is specific to two chosen command sets and a first-order error model. The supplement explains the extra pulse per step of memory and checks a different cost model.

## Connection to the release

The result uses exact calculations on rotations and optimization. It does not assume the release.

## Proof and calculations

Two independent blocks separated by fixed commands handle memory. A calculation using only the last two positions excludes any shorter sequence budget for quarter-turns.

The exact checks include 55,987 sequences through six commands. A separate symbolic calculation checks every allowed error direction when phase changes are free.

[Read the argument](../../studies/pulses/paper/paper.tex) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Verifies the ideal first and second matrix moments of the quarter-turn blocks and their combined average length. Python checks the calibration derivatives and the five-pulse lower bound.

* [Pulses.lean](../../formal/Pulses.lean) — `nominal`, `shorten`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Every command counts in the memory model. In the free-phase comparison, errors in charged pulses depend only on label and position. Individual runs can still have errors. No hardware test.

Independent review of the argument, evidence and priority is pending.

[Original explainer](https://phyous.github.io/quantum-rotations/) · [Source snapshot](https://github.com/phyous/quantum-rotations/tree/ff402b7021a7e7c0e606e997f0fead7940c1050a)
