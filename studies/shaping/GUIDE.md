# How fast can a machine take a step without ringing afterward?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#shaping) · [Full paper](../../docs/papers/shaping.pdf) · [Source](../../studies/shaping/paper.md) · [Lean](../../formal/Shaping.lean)

**173 · Vibration control · Minor · 9/20** · Research draft awaiting independent review

If a platform shakes after a move, a second well-timed push can cancel the vibration from the first. We asked how quickly a controller could cancel several different vibrations at once, including small errors in their predicted frequencies.

## What we found

We can tell when a known timing limit for a vibration-free command can be reached. If all the required pushes have positive weight, the unique fastest design survives small changes in the vibration frequencies and decay rates.

[Zhang and Cui · timing inequality](https://github.com/DelicateNorman/robust-shuttle-times/blob/462d33b732ea69d41ba795900ae8a078327c5aa9/proof.tex#L126-L184)

**Written proof · Exact certificate**

Four designs meet a known duration bound. The new part characterizes equality and treats continuation when the prescribed frequencies change.

## Why it matters

Nine pushes cancel four harmonics and their first-order sensitivity, saving 23.2% of the delay of four filters in series. When the frequencies shift and the four decay rates differ, a checked example with uneven delays saves 23.6%.

**Potential impact 9/20** · Research 2/4 · Practice 2/4 · Advance 2/4 · Reach 1/4

Four certified examples show when a known vibration-control limit is attainable. One saves 23.6% of the delay of four filters in series. Detuning must stay near a strictly positive design, and the model is linear.

The timing bound and the grid construction have earlier sources. The tests here decide when equality is possible. A new continuation argument and four interval certificates extend the shortest-time proof to detuned modes.

## Connection to the release

Zhang and Cui give the lower bound. Zero placement gives the paired design. Here a positive test function establishes uniqueness, even near the paired case.

## Proof and calculations

A nonnegative test function vanishes only at selected times. Every shortest solution must place its pushes there. A polynomial then fixes every weight, and a negative weight tells us the proposed shortest duration cannot work.

Four optimal designs checked over continuous intervals, including three with uneven spacing. The script encloses the impulse times and weights and checks the separating function between impulses.

[Read the argument](../../studies/shaping/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the four-harmonic polynomial, both cancellation moments, uniqueness from the folded equations and a positivity identity. The lower bound for continuous delays uses a contour integral in the paper.

* [Shaping.lean](../../formal/Shaping.lean) — `factor`, `cancel`, `unique`, `cut`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Nonnegative impulses in a linear model. The proof covers paired modes, small deviations from strictly positive designs and the specific detuned examples. Changes to the machine require a fresh design.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
