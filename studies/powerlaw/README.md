# Power-law stability of the full excitation spectrum of uniformly gapped spin rings

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/powerlaw.pdf) · [Review](review.md) · [Lean](../../formal/Powerlaw.lean)

For translation-invariant spin rings with a unique, uniformly gapped ground state, pair forces decaying faster than inverse square by any fixed power allow weak disorder of the same decay. At inverse square a fixed arbitrarily weak field can make the gap vanish in the limit under the half-ring cutoff.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py powerlaw` and `lean formal/Powerlaw.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Exact checks cover noncommuting reconnections, frequency projection, a correlated length register, 64 matrix units and 85,293 colorings of small rings.

All sufficiently long rings must have a simple uniform gap. The negative example uses a specific cutoff, discarding spans at least half the circumference. The proof uses recent locality estimates and gives no numerical disorder budget.

StudyPowerlaw.select checks extraction from weighted energy and local-bias estimates. StudyPowerlaw.separated checks a finite atomic separation inequality. Neither checks the quantum or thermodynamic arguments.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
