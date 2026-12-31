# Forecast length for dispatching a fleet with unequal standing losses

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/leakage.pdf) · [Review](review.md) · [Lean](../../formal/Leakage.lean)

For a fleet with distinct loss rates, the number of forecast bits grows with the number of stores and how small an energy reserve we allow. It can stay fixed as the schedule gets longer. For two stores, four bits suffice with 6.25% extra energy in the faster-leaking store alone, and this is sharp.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py leakage` and `lean formal/Leakage.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 grid.py && python3 fleet.py && python3 eliminate.py && python3 sharp.py
```

Checks 16,502 two-store cases and 1,574 fleet schedules. A second method finds plans in 2,880 small instances and runs 8,640 trials. A further 400 tests cover the sharp forecast bound with two to six stores.

Discharge only, known loss rates, fixed power limits and correct messages. The sharp leading term for arbitrary installations with more than two stores assumes each store receives a reserve. Constants can be large when loss rates are close.

Checks the two-store exchange and separation inequalities, priority threshold arithmetic and the recovery of an early decision. The schedule construction and full controller proof are on paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
