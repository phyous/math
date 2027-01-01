# Does knowing which way a particle is moving give away where it started?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#heading) · [Full paper](../../docs/papers/heading.pdf) · [Source](../../studies/heading/paper.md) · [Lean](../../formal/Heading.lean)

**148 · Statistical physics · Minor · 9/20** · Research draft awaiting independent review

Suppose you know where a particle is and roughly which way it’s moving. Trace the path backwards from each plausible direction. If most of those paths can only have come from a small part of the surface, you still have a clue about the starting point. How long that clue lasts depends on how concentrated the errors in the reading are, and on the test. The usual wait is the time after which position alone gives almost nothing away. In our designed example a yes-or-no test loses its advantage after 2.47 times the usual wait, while rare spikes keep the squared error large until 2.95. Ordinary measurement errors need not separate the two tests. The estimate of how positions spread is due to Golubev and Kamber.

## What we found

An imperfect reading of a particle’s direction can reveal where it started. For one deliberate choice of errors, two tests lose that ability at different times, 2.47 and 2.95 times the logarithm of surface area.

**Conditional extension · Model simulation**

Simulated paths test two designed angular errors. Faster general rates depend on a spectral bound. The unconditional argument covers particular surface families. Only the result that survives without the extra hypothesis contributes to the score.

## Why it matters

A simulation can pass one test of whether particles have spread evenly and still fail another. The formulas show how the choice of test and the precision of the direction reading change the wait.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

An angular-noise criterion lets variation and squared error retain memory for different times. The separation is constructed, with unconditional bounds restricted to specified surface families and starting regions.

Keeping partial information about direction can split two standard tests of mixing. The local proof now obtains both limiting thresholds without the eigenvalue conjecture for the stated starting regions.

## Connection to the release

Selberg’s conjectured bound gives stronger estimates on the whole surface. Counting overlapping disks gives the same limiting times at specified starting regions using a proved bound.

**[Selberg’s eigenvalue conjecture](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37630-L37632)**

The proposed bound of one quarter controls the full nonconstant spectrum once the other spectral terms are checked. A separate argument for the limiting profiles uses the proved bound of three sixteenths and a local count.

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

Ideal motion on negatively curved surfaces. The two numbers belong to one constructed error pattern. The proof without the conjecture applies to the starting regions and surface families detailed in the paper.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
