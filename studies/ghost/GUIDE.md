# Can two bright sources make a telescope see a third?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#ghost) · [Full paper](../../docs/papers/ghost.pdf) · [Source](../../studies/ghost/paper.md) · [Lean](../../formal/Ghost.lean)

**101 · Astronomical imaging** · Research draft awaiting independent review

Picture a screen with tiny holes in front of a row of sensors. Each star casts a different pattern through the holes. Two photons hitting the same sensor in one frame still produce just one click. Adding up the clicks as if the patterns combined perfectly can make an empty spot look bright.

## What we found

In our simulated camera, averaging 256 frames brought the biggest false peak down from 7.1% to 1.3% of a real peak. Even with all counting noise averaged away, about 1.1% remained. We found a formula for that effect.

[Detector model](https://arxiv.org/abs/2208.10350)

## Why it matters

A longer exposure can leave a small false source in the same spot. The formula tells an instrument designer when correcting the detector response could help more than collecting additional frames.

## Connection to the release

The spatial prediction holds independently. A proposed joint Sato–Tate law extends it to one fixed pixel over changing prime mask lengths for typical integer source positions.

**[Joint Sato–Tate distribution](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37664-L37670)**

For a typical integer scene, the proposed law applied to a product of curves would give the same distribution at one fixed empty position as the prime length varies. The six-source check uses 57 curves. Symmetric scenes can behave differently.

[Full source map](../source/APPLICATIONS.md#ghost) · [What the statement audit checks](../source/README.md)

## Proof and calculations

We separate random counting errors from patterns that repeat each frame. Counting points on curves gives the distribution of the repeating part and its largest possible peak in the large-mask limit. We also work out how bright a new source has to be for this decoder to pick it out anywhere.

We checked 1,743 empty positions two ways and simulated 1,024 exposures at each of three frame counts. A target in the hardest spot moved from below to above the strongest false signal on the predicted sides of the threshold.

[Read the argument](../../studies/ghost/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks finite product decomposition, the sign average, bracket algebra, all six collision witnesses, example constants and the recovery margin. The monodromy, probability limits and conditional transfer are written arguments.

* [Ghost.lean](../../formal/Ghost.lean) — `allOrders`, `twoSigns`, `transvection`, `isolated`, `sixVariance`, `twoSourceConstants`, `faintMargin`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

A one-dimensional cyclic mask, independent photon counts and direct linear decoding of one-bit readings. These are model calculations. Estimating the underlying light intensity first can remove this effect in the infinite-exposure limit.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
