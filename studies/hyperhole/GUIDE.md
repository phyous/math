# How cold does a black hole have to get before a tiny field starts growing?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#hyperhole) · [Full paper](../../docs/papers/hyperhole.pdf) · [Source](../../studies/hyperhole/paper.md) · [Lean](../../formal/Hyperhole.lean)

**75 · Black hole theory** · Research draft awaiting independent review

In this model, waves travel out from a black hole and reflect at the far edge of space. Cooling the hole far enough can turn a tiny disturbance into a growing wave. We tested two ways of reflecting it. One lets the growth start at a temperature about 49 times higher than the other.

## What we found

For a black hole with a negatively curved horizon in a model universe, changing how the field reflects at the edge of space shifts the critical temperature by a factor of 49.3.

## Why it matters

We can now test numerical simulations against two tightly bounded temperatures. We also pinpoint when wrapping the horizon into a smaller surface can change the answer.

## Connection to the release

The weight-zero Selberg bound proposed in gln is equivalent to either exact threshold staying the same for every principal congruence horizon. The plane values and wider all-level bounds hold independently.

**[Selberg’s eigenvalue conjecture](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37630-L37632)**

For either reflection rule, having exactly the same onset as the plane on every mean-zero principal congruence horizon is equivalent to the classical weight-zero Selberg bound. The two plane values use no conjecture.

[Full source map](../source/APPLICATIONS.md#hyperhole) · [What the statement audit checks](../source/README.md)

## Proof and calculations

We reduce the stability question to the sign of an energy integral and bracket the first change of sign. Unusually slow waves on the horizon would raise the critical temperature. That gives a way to translate a question about curved surfaces into a question about stability.

Exact integer interval arithmetic checks both sides of each transition and two further pairs for wrapped horizons. The two plane thresholds are about 0.381206 and 0.007733 times the temperature at zero mass parameter.

[Read the argument](../../studies/hyperhole/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Verifies four algebraic identities for the radial energy and two rational controls. Python certifies the transition brackets.

* [Hyperhole.lean](../../formal/Hyperhole.lean) — `denominator`, `horizon`, `monotonicity`, `groundState`, `knownBound`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Linear conformal scalar in four-dimensional anti-de Sitter space. The factor applies to the hyperbolic plane. On finite-area quotients we exclude disturbances constant across the horizon.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
