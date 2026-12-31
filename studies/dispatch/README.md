# A 1 + 1/√3 bound for longest processing time first under expanding eligibility

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/dispatch.pdf) · [Review](review.md) · [Lean](../../formal/Dispatch.lean)

Sending the farthest parcels first never needs more than 57.74% extra time, even when drones differ in speed and range. Kovács proved this ceiling in 2010 for unlimited range. We proved that it survives range limits, where the old guarantee was 61.81%.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py dispatch` and `lean formal/Dispatch.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

We checked all tie choices on 41,496 inputs. A two-parcel example breaks the guarantee when a drone that can fly the first trip is barred from the second.

We answer a published question about the guarantee. The number 57.74% is not ours. The exact worst case for this rule remains open between 54% and 57.74%, with or without range limits. More complex methods can guarantee less extra time in some cases. Each trip serves one parcel and charging takes negligible time.

We verify the core inequalities comparing greedy and optimal loads, including the two exceptional weights.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
