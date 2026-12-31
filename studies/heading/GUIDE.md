# Does knowing which way a particle is moving give away where it started?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#heading) · [Full paper](../../docs/papers/heading.pdf) · [Source](../../studies/heading/paper.md) · [Lean](../../formal/Heading.lean)

**40 · Statistical physics** · Research draft awaiting independent review

Suppose you know where a particle is and roughly which way it’s moving. Trace the path backwards from each plausible direction. If most of those paths can only have come from a small part of the surface, you still have a clue about the starting point. How long that clue lasts depends on how concentrated the errors in the reading are, and on the test. The usual wait is the time after which position alone gives almost nothing away. In our designed example a yes-or-no test loses its advantage after 2.47 times the usual wait, while rare spikes keep the squared error large until 2.95. Ordinary measurement errors need not separate the two tests. The estimate of how positions spread is due to Golubev and Kamber.

## What we found

An imperfect reading of a particle’s direction can still reveal where it started. For an error pattern built to separate two tests, one settles after 2.47 times the usual wait and the other after 2.95. This assumes a spectral bound not proved for all our surfaces.

## Why it matters

A simulation can pass one test of whether particles have spread evenly and still fail another. The formulas show how the choice of test and the precision of the direction reading change the wait.

## Connection to the release

The proposed Selberg bound in gln supplies the missing cusp eigenvalue estimate for a family of prime-level surfaces. It controls the correlation between two attempts to reconstruct a path from its reported heading.

**[Selberg’s eigenvalue conjecture](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37630-L37632)**

At weight zero the proposed bound eliminates low nonconstant cusp modes on a family of prime-level surfaces. The paper treats the remaining spectrum separately. The bounds themselves apply to any surface satisfying the stated spectral condition.

[Full source map](../source/APPLICATIONS.md#heading) · [What the statement audit checks](../source/README.md)

## Proof and calculations

We group possible errors into narrow angular intervals. The chance of the interval containing the true error determines how useful the clue is. A separate bound handles unknown times since the last turn, which the position-only experiment did not measure.

We checked 2,000 reconstructions and simulated 40,000 randomly turning paths per test size. With a progressively more precise heading, 18.96% passed the mathematical test. The limit is 19.04%. Treating the number of turns and the last turn’s timing as independent gave 30.85%.

[Read the argument](../../studies/heading/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the reverse-flight identity, finite weighted kernel and light-cell inequalities, a sum of volume bounds and the precision calculation. The spectral and probability arguments are written out.

* [Heading.lean](../../formal/Heading.lean) — `reverse_trace`, `schur`, `light_cells`, `volumes`, `effective`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Ideal motion on large negatively curved surfaces. For our example family the spectral bound is Selberg’s conjecture, which has been proved up to level 880. The two numbers belong to one designed pattern of angular errors. With random long runs, a sharp transition can disappear altogether.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
