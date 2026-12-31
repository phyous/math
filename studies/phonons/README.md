# Sharp saturation orders for quadratic collision invariants of odd periodic FPUT chains

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/phonons.pdf) · [Review](review.md) · [Lean](../../formal/Phonons.lean)

In a vibrating chain, ignoring some interactions can make energy totals look fixed when they can change. We found the cutoff for every odd chain if no allowed interaction has zero strength. A 49-particle ring then needs interactions among nine waves.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py phonons` and `lean formal/Phonons.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

The calculation recovers four published counts for interactions of up to five waves. It checks the constructive bound through 101 particles. In six cases an exhaustive search at one order lower shows exactly which restrictions would still be left.

We count diagonal quadratic laws shared by all allowed exact resonances of odd periodic chains, starting at six waves. We give the final count and where it is reached, not the count at every step. Interactions with zero strength in a specific chain can delay the cutoff. The result does not predict a relaxation time.

Verifies the symmetry recurrence over rational coefficients, the sign imbalance bound and the two congruence obstacles for the exceptional five-wave cycle. The full classification uses a written proof.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
