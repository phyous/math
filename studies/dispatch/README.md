# A 1 + 1/√3 bound for longest processing time first under expanding eligibility

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/dispatch.pdf) · [Review](review.md) · [Lean](../../formal/Dispatch.lean)

We proved that a simple dispatch rule needs at most 57.74% more time than the best schedule, even with different drone speeds and ranges. The old guarantee allowed 61.81% extra time.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py dispatch` and `lean formal/Dispatch.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

We checked all tie choices on 41,496 inputs. A two-parcel example breaks the guarantee when a drone that can fly the first trip is barred from the second.

We answer a published question about the guarantee. The exact worst case remains open. Each trip serves one parcel and charging takes negligible time.

We verify the core inequalities comparing greedy and optimal loads, including the two exceptional weights.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
