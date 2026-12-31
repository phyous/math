# Which seating rule fits more people at the table?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#ladder) · [Full paper](../../docs/papers/ladder.pdf) · [Source](../../studies/ladder/paper.md) · [Lean](../../formal/Ladder.lean)

**74 · Statistical mechanics** · Research draft awaiting independent review

Start with an empty table. Each guest chooses a legal seat at random until nobody else can sit. A second model gives equal chances to every layout where nobody else fits. Both models can end in exactly the same layouts, yet they give very different odds of a full table.

## What we found

Nobody can sit opposite or next to another guest. We reproduced a result showing that picking one available seat at a time randomly beats picking a random finished layout at every meaningful headcount target.

## Why it matters

The same rule models particles sticking to a narrow surface. We show exactly which way a uniform model of final arrangements biases the chance of high coverage, even for small samples.

## Connection to the release

A previous public solution covers the same probability comparison. This reproduction uses arrival times and local integrals. It stays outside the discovery count.

[Prior result](https://openrsi.foundation/openrsi-physics/commons/p/PC-090400/) · We list this study as a reproduction.

## Proof and calculations

Even if we know which other columns will end up empty, the chance of a particular empty column under random arrivals never exceeds one third. This sharp bound lets us compare the two rules at every possible attendance target.

Two independent calculations agree for every pattern through ten columns. Exact integration checks the conditional bound and every headcount comparison through fourteen columns. The proof covers all lengths.

[Read the argument](../../studies/ladder/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the three polynomial factorizations for the local vacancy bound and a probability mixture identity. The probability and induction arguments are written proofs.

* [Ladder.lean](../../formal/Ladder.lean) — `low`, `middle`, `high`, `mixture`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The table has two rows with open ends. Only immediate horizontal and vertical neighbors are excluded. The comparison concerns probabilities across many runs.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
