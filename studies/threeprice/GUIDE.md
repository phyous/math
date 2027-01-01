# How fast can we decide whether three integers sum to zero?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#threeprice) · [Full paper](../../docs/papers/threeprice.pdf) · [Source](../../studies/threeprice/paper.md) · [Lean](../../formal/Threeprice.lean)

**133 · Algorithms · Minor · 9/20** · Research draft awaiting independent review

A geometric bound prices the two inputs separately after charging for their shared data. This makes room for a longer retained suffix, so the algorithm has less work to do when recovering the answer.

## What we found

The time exponent for deciding whether three integers sum to zero falls from 1.814633 to 1.8145806374. A later paper builds on the method to claim 1.81453948.

[Priyam Awasthi, public scalene comparison and parameter choices](https://github.com/priyam-awasthi/3sum-scalene-1814633/tree/8ec29a7f006accc378752110369f87edff382235)

**Written proof · Partial check**

The local checks cover interpolation and cost accounting. A linked Lean submission addresses the competition statement. The reported bound has already been improved.

## Why it matters

The problem asks for just one bit, yet the fastest known guarantees depend on the cost of large tables of intermediate sums. Two exact matches between table indices let an algorithm avoid some of that cost.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

The separate treatment of three costs lowered the exponent by about 0.000052. A later paper credits the method and improves the number. There is no demonstrated runtime gain.

The result improves a contested time bound for integer 3SUM by keeping the unequal costs of two matched inputs through the final geometric estimate.

## Connection to the release

Tensor rank turns the cost of a table calculation into distances in a curved space. Three different linear bounds turn those distances back into a tighter exponent.

## Proof and calculations

The proof bounds the three sides of a comparison triangle separately, then treats medians at each corner. It converts the resulting tensor estimate into a strict time bound for a deterministic program.

Exact rational interpolation checks 5,184 basis coefficients. An independent calculation rejects four near misses, and a relaxed numerical example comes within two hundred-billionths of the price ceiling.

[Read the argument](../../studies/threeprice/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

The standalone file verifies the arithmetic certificate and the time schedule. The separate 1,895-module competition source proves the full signed word RAM statement with the earlier machine construction.

* [Threeprice.lean](../../formal/Threeprice.lean) — `displacement`, `supportingPlanes`, `rectangles`, `recombine`, `shortTip`, `longTip`, `ledger`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

This is an asymptotic existence result on a fixed word RAM with polynomially bounded integers. Its constants are too large to infer a practical speedup. The theorem gives a decision bit, without counts or witnesses.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
