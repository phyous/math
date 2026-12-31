# How soon can a light pattern come back into focus?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#talbot) · [Full paper](../../docs/papers/talbot.pdf) · [Source](../../studies/talbot/paper.md) · [Lean](../../formal/Talbot.lean)

**24 · Wave optics** · Research draft awaiting independent review

A grating splits light into waves that travel at different angles. Sometimes they line up again and the original pattern reappears without a lens. For nine waves, we found a grating spacing that brings them back together about eight times sooner than the conventional family of solutions. The shortcut vanishes at fifteen waves under the same phase tolerance.

## What we found

For nine waves, a repeating pattern can return in 244 wavelengths instead of 2,028. We found shorter paths for eleven and thirteen waves too. For fifteen or more, the usual sequence of phase turns wins.

## Why it matters

Designers can check how short a lensless imaging system could be if they can choose the spacing of the repeating pattern.

## Connection to the release

Independent. We used the Helmholtz equation, rational inequalities and finite differences.

## Proof and calculations

The proof bounds how many whole phase turns are possible before a proposed return. A finite search handles the smaller bands. A bound on how quickly the phase can bend takes over for all larger bands.

The exact search considered 1,142,245 extensions of partial phase sequences. A second method reproduced the first nine bandwidths. Increasing the phase tolerance to 9° can bring the shortcut back.

[Read the argument](../../studies/talbot/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the four exact feasible designs at 9, 11, 13 and 15 orders, including their active boundaries, and two polynomial identities. The optimality search and analytic extension are separate.

* [Talbot.lean](../../formal/Talbot.lean) — `nine`, `eleven`, `thirteen`, `fifteen`, `inversion`, `quartic`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

We require every order to return within 3.6° of the central phase. The result assumes scalar monochromatic light and an infinite periodic field with a fixed number of consecutive orders. Real materials and finite apertures are outside the model.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
