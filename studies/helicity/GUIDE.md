# Can radio light tell which way a magnetic field twists?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#helicity) · [Full paper](../../docs/papers/helicity.pdf) · [Source](../../studies/helicity/paper.md) · [Lean](../../formal/Helicity.lean)

**174 · Radio astronomy · Minor · 9/20** · Research draft awaiting independent review

Radio waves rotate as they pass through magnetized gas. We found that the rotation can mask the direction of the field’s twist even if we could look from every angle. In our simple model, whether a certain curve closes on itself decides when there are two possible answers.

## What we found

In a uniform slab, imagine following the path made by adding up the magnetic field through the slab. For a simple open path, observations from every direction around one cone fix the field. Closing the path leaves exactly two possible orientations.

[Buffoli · depth reversal](https://arxiv.org/abs/2607.09569)

**Written proof · Examples only**

Reversed loops have matching simulated polarization. The ambiguity applies to a uniform slab with the stated field geometry and emission assumptions.

## Why it matters

The two orientations can give opposite magnetic twists. Knowing exactly which ambiguity remains helps separate information in the light from assumptions about the field.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

The calculation identifies exactly which field orientations remain ambiguous after a full cone of observations. It extends a known reversal symmetry in a uniform slab. A single telescope view cannot supply these data.

The result characterizes all the fields consistent with the data for a simple path in a uniform slab. It requires views from every azimuth at one tilt. Buffoli derived the underlying reversal symmetry.

## Connection to the release

Independent of the math release. We use Fourier transforms of matrix measures and plane curves.

## Proof and calculations

We turn the observed polarization into a map of a curve traced by the accumulated field. A geometric constraint recovers the missing component of the measurements. Traversing a closed curve backwards leaves the signal unchanged and reverses its signed area.

Reversing the loop gave the same polarized signal at nine directions and five frequencies to better than one part in 100 billion in normalized units. A small added field that opened the curve gave a clear difference. A separate example preserves even the field at both faces.

[Read the argument](../../studies/helicity/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the two polarization combinations, the projection that rules out a missing arc and the algebra for the reversed loop. The full analytic proof is in the paper.

* [Helicity.lean](../../formal/Helicity.lean) — `first`, `second`, `normal`, `loop`, `loopIntegral`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Exact polarization at every azimuth around the same slab, with a simple regular path. A single view of a distant source does not supply those data.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
