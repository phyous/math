# How soon can a light pattern come back into focus?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#talbot) · [Full paper](../../docs/papers/talbot.pdf) · [Source](../../studies/talbot/paper.md) · [Lean](../../formal/Talbot.lean)

**185 · Wave optics · Minor · 9/20** · Research draft awaiting independent review

A grating splits light into waves that travel at different angles. Sometimes they line up again and the original pattern reappears without a lens. For nine waves, we found a grating spacing that brings them back together about eight times sooner than the conventional family of solutions. The shortcut vanishes at fifteen waves under the same phase tolerance.

## What we found

With a 3.6° phase tolerance, a pattern of nine waves can return in 244 wavelengths instead of 2,028. At fifteen or more waves, the usual sequence of turns wins. That switch depends on the tolerance.

[Thomae, Sandfuchs and Brunner · earlier imaging work](https://doi.org/10.1364/JOSAA.32.002365)

**Finite result · Exact certificate**

A bounded integer search checks recurrence in the specified phase tolerance. It does not include material dispersion or imperfections in preparing the waves.

## Why it matters

Earlier work found irregular near-perfect images. This calculation tells us when they can actually shorten the distance at a chosen precision.

**Potential impact 9/20** · Research 2/4 · Practice 2/4 · Advance 2/4 · Reach 1/4

Irregular returns were known. At one tolerance the shortest such design reduces the distance from 2,028 to 244 wavelengths for nine orders. The comparison reverses from 15 orders on and depends on ideal light.

Thomae, Sandfuchs and Brunner already investigated near-perfect refocusing outside the usual phase pattern. The result retained here is a shortest-distance guarantee at a fixed tolerance. Changing that tolerance can move the switch at fifteen orders.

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
