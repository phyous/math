# Why two sensitivity estimates cannot both be tight

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#grading) · [Full paper](../../docs/papers/grading.pdf) · [Source](../../studies/grading/paper.md) · [Lean](../../formal/Grading.lean)

**18 · Analysis of Boolean functions · Significant · 14/20** · Research draft awaiting independent review

The bound uses uniform inputs and assigns positive sign at zero. Big O Speedrun verified the coefficient 857715902903/430000000000 in Lean. The paper proves the slightly sharper expression involving π.

## What we found

For a degree d polynomial on n bits, the average number of bits that flip its sign when reversed is at most (5/√(2π) − 1/43,000) d√n. Eight closely spaced tests force a gap between two earlier estimates.

[Lebedev, Theorem 1.1 and Lemma 2.1](https://github.com/NLebedev/ptf-sensitivity/blob/a03d2eb2a3ac7976c3a63b5fe6e71f836c98d074/paper/threshold.pdf)

**Written proof · Partial check**

The linked full Lean proof covers the rational bound in the competition model. The site checks constants, 19 exact cubes and eight large binomial profiles. The sharper expression involving π uses the paper.

## Why it matters

The numerical gain is small. The reason for it identifies an extra constraint on weighted polynomial spaces that was absent from the earlier edge and energy comparison.

**Potential impact 14/20** · Research 3/4 · Practice 0/4 · Advance 3/4 · Reach 2/4

A new test for near equality couples two estimates for polynomial thresholds. It improves a universal bound and could guide stronger inequalities on the cube. The numerical change is tiny and has no demonstrated application.

The proof supplies a new obstruction to joint equality in the reflected grading method. The absolute improvement is small.

## Connection to the release

A degree bound turns multiplication by one bit into a matrix with only three active diagonals of blocks. This makes a finite-difference identity available for the spectrum and translates it into information about the locations of sensitive vertices.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

[Search record, objection and recheck](audit.json)

## Proof and calculations

A coordinate crosses a sensitive edge or one of the remaining edges. Near equality constrains how much matrix energy can be placed farther away. Testing the same spectrum globally and with weights proportional to a function of sensitivity forces a discrepancy.

Exact checks cover 7,260 entry costs, 713,008 binomial steps and 19 weighted cubes. An independent numerical test covers 288 further examples. Eighteen false variants failed.

[Read the argument](../../studies/grading/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

StudyGrading checks three scalar steps. Big O Speedrun verified the separate full Lean proof of the rational coefficient in its competition model. Section 8 links the receipt. The slightly sharper bound involving π uses the written proof.

* [Grading.lean](../../formal/Grading.lean) — `combine`, `score`, `gain`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The optimal universal coefficient is unknown. Even majority requires a limiting coefficient of about 0.798, while this upper bound is about 1.995.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
