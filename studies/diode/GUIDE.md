# How much more heat can a rod pass in one direction than the other?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#diode) · [Full paper](../../docs/papers/diode.pdf) · [Source](../../studies/diode/paper.md) · [Lean](../../formal/Diode.lean)

**183 · Heat transfer · Minor · 9/20** · Research draft awaiting independent review

Turn a layered rod around between a hot wall and a cold one. Each layer now operates at a different temperature. We designed four ideal materials that all conduct poorly in one orientation, giving more than 21 times as much heat flow in the other.

## What we found

For materials with U-shaped conductivity curves the best ratio of heat flow in opposite directions grows like the square of the number of materials, if their conductivity contrast can keep growing. Earlier bounds cap the ratio at three for straight-line curves.

[EDGE · optimum for a fixed library](https://github.com/LUOLINGc325/EDGE-Public/blob/966754083afb10833d85582cd4d2590ecd8db476/papers/thermal-library-global-design/paper.md)

**Written proof · Partial check**

Enclosures compare layer orders in a specified example. The growth law requires the imposed conductivity profile and ideal thermal contacts.

## Why it matters

The design tells researchers where each material’s conductivity should reach its minimum. It also shows why repeating the same layers cannot indefinitely increase the effect.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

The square growth law shows how adding materials can strengthen one-way heat flow in a model. It also requires steadily increasing conductivity contrast, so the gain cannot persist with a fixed materials library.

The result is a sharp growth exponent for a growing library of polynomial laws. The linear ceiling of three follows from earlier bounds. Unbounded growth requires the conductivity contrast itself to increase without limit.

## Connection to the release

Independent. We use Fourier’s heat law, polynomial interpolation and integral inequalities.

## Proof and calculations

Assign each material the temperature ranges it experiences, even when it appears in several layers. A lower bound on the area under each conductivity curve limits the ratio. An explicit family of curves gives the matching growth rate.

The four-layer ratio lies between 21.402 and 21.403. All 23 different orders of the same layers give less than 8.339 in the designated direction. The paper supplies bounds for other numbers of materials.

[Read the argument](../../studies/diode/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the forward integral bound for arbitrary ordered rational partitions in the quadratic design, its reverse formula and a cubic inequality. The general degree theorem is on paper.

* [Diode.lean](../../formal/Diode.lean) — `square`, `forwardTail`, `forward`, `reverse`, `cubic`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

One-dimensional steady heat flow with ideal contacts. The construction needs ever more extreme materials. A fixed upper and lower conductivity would cap the gain regardless of the number of layers.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
