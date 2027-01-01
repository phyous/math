# How fast can we decide whether three integers sum to zero?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#threeprice) · [Full paper](../../docs/papers/threeprice.pdf) · [Source](../../studies/threeprice/paper.md) · [Lean](../../formal/Threeprice.lean)

**38 · Algorithms · Significant · 15/20** · Research draft awaiting independent review

A geometric bound prices the two inputs separately after charging for their shared data. This makes room for a longer retained suffix, so the algorithm has less work to do when recovering the answer.

## What we found

For n integers, the worst-case time exponent for deciding whether three distinct positions sum to zero falls to 1.8145806374. The closest public claim we found was 1.814633.

[Priyam Awasthi, public scalene comparison and parameter choices](https://github.com/priyam-awasthi/3sum-scalene-1814633/tree/8ec29a7f006accc378752110369f87edff382235)

## Why it matters

The problem asks for just one bit, yet the fastest known guarantees depend on the cost of large tables of intermediate sums. Two exact matches between table indices let an algorithm avoid some of that cost.

**Potential impact 15/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 3/4

Lowers a competitive deterministic exponent with a method for pricing shared indices in tensor algorithms. The very large fixed constants leave practical speed unresolved.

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
