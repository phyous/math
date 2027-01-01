# The affine-length transition and angular resolution of a single first-arrival experiment in vacuum collapse

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/snapshot.pdf) · [Review](review.md) · [Lean](../../formal/Snapshot.lean)

Yes in the proposed model, even with bounded calibration errors. Compare the inferred lengths of light paths across the sky for one late emission and pick a direction near the minimum. The angular error tends to zero as the emission approaches the singularity.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py snapshot` and `lean formal/Snapshot.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Direct integration at 42 settings, 24,555 perturbed return samples and 46,020 rotated disk tests challenge the estimates. A separate control loses angular precision when the contraction rates are too far apart.

The experiment uses ideal limiting affine lengths from many rays of a single emission. It requires relative precision. No finite detector performance, independent proof of the proposed collapse or answer on smooth passage at the exceptional generator is claimed.

Six statements verify the quadratic cancellation, inverse displacement step, product telescoping, angular pinching, comparison identity and common-error construction over rational numbers.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
