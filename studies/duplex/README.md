# Two-sided Newtonian observations at fixed integrals, universal lines and separated extreme events

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/duplex.pdf) · [Review](review.md) · [Lean](../../formal/Duplex.lean)

Assuming the proposed orbit construction for six or more gravitating bodies, two coded readings can agree with algorithmically random probability even in the center-of-mass frame at fixed energy and angular momentum, or at zero energy.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py duplex` and `lean formal/Duplex.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Inverts the Kepler time equation, checks two-ended phase cancellation, decodes trial numbers and tests exact finite probability tables.

The physics depends on OpenAI’s proposed Newtonian construction, which we did not independently verify. The proof assumes ideal measurements and a computable launch distribution with positive continuous density. The full pair law remains open.

Seven inequalities cover the stopping guard, trial costs, clearance, common shifts, reserved weights, missing lines and separation of conditional laws.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
