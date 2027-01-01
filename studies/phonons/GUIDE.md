# How many interacting waves must a model include to tell which energy totals stay fixed?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#phonons) · [Full paper](../../docs/papers/phonons.pdf) · [Source](../../studies/phonons/paper.md) · [Lean](../../formal/Phonons.lean)

**100 · Nonlinear lattice dynamics · Significant · 13/20** · Research draft awaiting independent review

A simulation usually keeps just the simplest ways waves can trade energy. That can make moving energy between groups of waves mathematically impossible. We found exactly how many waves have to be allowed to interact before the list of these restrictions stops shrinking in the idealized model. The model assumes every allowed interaction really acts. If the springs have only a quartic correction, odd-numbered groups of waves do not interact. The 49-particle ring then keeps its extra laws until at least 14 waves.

## What we found

In a vibrating chain, ignoring some interactions can make energy totals look fixed when they can change. We found the cutoff for every odd chain if no allowed interaction has zero strength. A 49-particle ring then needs interactions among nine waves.

**Written proof · Partial check**

Small odd chains check interaction counts. The all-size argument assumes each permitted resonance has nonzero strength. The calculation does not predict a thermalization time.

## Why it matters

A model of the 49-particle chain limited to eight waves leaves three extra conservation laws. We can now tell in advance how far an exact-resonance calculation must go to avoid this source of artificial restrictions.

**Potential impact 13/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 1/4

A sharp interaction order for every odd ring determines when exact resonances stop removing quadratic invariants. This guides truncations only if allowed couplings actually occur.



## Connection to the release

Independent. We used roots of unity, finite Fourier analysis and momentum conservation.

## Proof and calculations

Pair waves traveling in opposite directions. A trigonometric identity turns the remaining relationships into sums of points on a circle. The largest prime dividing the number of particles fixes a basic cost. Satisfying the rule for momentum can require up to two more waves.

The calculation recovers four published counts for interactions of up to five waves. It checks the constructive bound through 101 particles. In six cases an exhaustive search at one order lower shows exactly which restrictions would still be left.

[Read the argument](../../studies/phonons/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Verifies the symmetry recurrence over rational coefficients, the sign imbalance bound and the two congruence obstacles for the exceptional five-wave cycle. The full classification uses a written proof.

* [Phonons.lean](../../formal/Phonons.lean) — `sextet_symmetry`, `coset_imbalance`, `shifted_opposites`, `shifted_same`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

We count diagonal quadratic laws shared by all allowed exact resonances of odd periodic chains, starting at six waves. We give the final count and where it is reached, not the count at every step. Interactions with zero strength in a specific chain can delay the cutoff. The result does not predict a relaxation time.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
