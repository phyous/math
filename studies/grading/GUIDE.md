# Why two sensitivity estimates cannot both be tight

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#grading) · [Full paper](../../docs/papers/grading.pdf) · [Source](../../studies/grading/paper.md) · [Lean](../../formal/Grading.lean)

**10 · Analysis of Boolean functions · Significant · 14/20** · Research draft awaiting independent review

The estimate holds for every dimension and degree under the uniform distribution with positive sign at zero. A basic triangular test saves 10⁻⁷ and averaging 21 shifted tests saves 10⁻⁶.

## What we found

For polynomial thresholds on the Boolean cube the average sensitivity is at most (5/√(2π) − 10⁻⁶) times the degree times √n. An identity tested near the center of the spectrum rules out approaching equality in two earlier bounds together.

[Lebedev, Theorem 1.1 and Lemma 2.1](https://github.com/NLebedev/ptf-sensitivity/blob/a03d2eb2a3ac7976c3a63b5fe6e71f836c98d074/paper/threshold.pdf)

**Written proof · Partial check**

Exact tests check the matrix identities on small cubes, profile differences and scalar margins. The uniform spectral and trace estimates still require the paper’s argument.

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

Exact arithmetic covers 19 weighted cubes, all individual diagonal entries in the localized identity, 1,225 spectral identities and 30,430 profile steps. A separate numerical implementation tests 288 models.

[Read the argument](../../studies/grading/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

StudyGrading checks the cancellation of the two estimates and the final implication from the smoothed test to a saving of 10⁻⁶. The matrix inequalities, test averages and uniform comparison are proved in writing.

* [Grading.lean](../../formal/Grading.lean) — `combine`, `smoothCost`, `obstruction`, `gain`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The optimal universal coefficient is unknown. Even majority requires a limiting coefficient of about 0.798, while this upper bound is about 1.995.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
