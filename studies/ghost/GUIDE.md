# Can two bright sources make a telescope see a third?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#ghost) · [Full paper](../../docs/papers/ghost.pdf) · [Source](../../studies/ghost/paper.md) · [Lean](../../formal/Ghost.lean)

**147 · Astronomical imaging · Minor · 9/20** · Research draft awaiting independent review

Picture a screen with tiny holes in front of a row of sensors. Each star casts a different pattern through the holes. Two photons hitting the same sensor in one frame still produce just one click. Adding up the clicks as if the patterns combined perfectly can make an empty spot look bright. This is a flaw of the simple recipe, not a limit of the camera. If you first divide each reading by the average for its pattern of known shadows, you can find far fainter stars in the same frames.

## What we found

With a simple linear decoder, our simulated camera kept a false peak at about 1.1% of a real one even after all counting noise was averaged away. We found a formula for that effect. It belongs to the decoder. A better decoder on the same frames mostly removes it.

**Conditional extension · Model simulation**

The false peaks and their reduction are measured on simulated scenes. The extension to typical long masks requires a separate arithmetic hypothesis. Only the result that survives without the extra hypothesis contributes to the score.

## Why it matters

A longer exposure can leave a small false source in the same spot. The formula tells an instrument designer when changing the decoder will help more than collecting additional frames.

**Potential impact 9/20** · Research 2/4 · Practice 2/4 · Advance 2/4 · Reach 1/4

The normalization repairs a striking failure for one simulated mask and known bright sources. The narrow decoder assumptions and lack of hardware or general scene tests limit the claim.



## Connection to the release

The spatial prediction holds independently. A proposed joint Sato–Tate law extends it to one fixed pixel over changing prime mask lengths for typical integer source positions.

**[Joint Sato–Tate distribution](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37664-L37670)**

For a typical integer scene, the proposed law applied to a product of curves would give the same distribution at one fixed empty position as the prime length varies. The six-source check uses 57 curves. Symmetric scenes can behave differently.

[Full source map](../source/APPLICATIONS.md#ghost) · [What the statement audit checks](../source/README.md)

## Proof and calculations

We separate random counting errors from patterns that repeat each frame. Counting points on curves gives the distribution of the repeating part and its largest possible peak in the large-mask limit. We also work out how bright a new source has to be for this decoder to pick it out anywhere.

We checked 1,743 empty positions two ways and simulated 1,024 exposures at each of three frame counts. A target in the hardest spot moved from below to above the strongest false signal on the predicted sides of the threshold. In a separate test the simple decoder missed a faint source in all 500 trials. A decoder that corrects for the known shadows found it in 499.

[Read the argument](../../studies/ghost/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks finite product decomposition, the sign average, bracket algebra, all six collision witnesses, example constants and the recovery margin. The monodromy, probability limits and conditional transfer are written arguments.

* [Ghost.lean](../../formal/Ghost.lean) — `allOrders`, `twoSigns`, `transvection`, `isolated`, `sixVariance`, `twoSourceConstants`, `faintMargin`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

A one-dimensional cyclic mask, independent photon counts and direct linear decoding of one-bit readings. These are model calculations. The formulas are limits for very long masks. With three or more sources the one that includes counting noise often fails at realistic sizes.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
