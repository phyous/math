# Simultaneous nonvanishing of angular moments on almost all planar shells

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/compass.pdf) · [Review](review.md) · [Lean](../../formal/Compass.lean)

Bannai and Miezaki conjectured in 2010 that no ring of points on a flat grid passes the angular test. We prove the density version. The imbalance survives on almost all occupied rings of every primitive planar grid. The claim for every single ring stays open.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py compass` and `lean formal/Compass.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

Five angular tests on 126,931 occupied rings across 512 forms gave 634,655 nonzero sums. Changing to a lower frequency produced 1,822 exact zeros where the field symmetry permits them.

The result concerns primitive integral planar grids and counts occupied radii in the limit. It tests frequencies allowed by the underlying number field. The discrepancy bound is for fundamental discriminants. The full conjecture about every ring stays open in general, and the bound on how far to search for a chosen ring is conditional.

Proves the cancellation determinant, growth of a translated support, the step count and a conductor identity. Unique factorization of ideals and the analytic counting argument are on paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
