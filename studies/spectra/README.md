# Sharp calibration limits for molecular mass-ratio tests across redshifts

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/spectra.pdf) · [Review](review.md) · [Lean](../../formal/Spectra.lean)

Dropping one line from a 2010 list of eleven hydrogen-deuteride lines raises the worst-case error from 0.98 to 23.72 parts per million. With a later list of 28 lines, the error stays at 0.65 with or without that line.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py spectra` and `lean formal/Spectra.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && uv run --python 3.12 crosscheck.py && python3 hd_lines.py
```

The exact calculation and a direct fit of the full calibration model agree on both error limits across nine redshifts. One published observation lacked a different line from the best trio. Restricting the design to its nine listed transitions gives 1.478 parts per million.

A design calculation with published wavelengths and redshifts. We assume all selected lines are measurable, with specified velocity errors. We did not measure a mass change or demonstrate the required precision on a telescope.

Checks secant cancellation, interval inequalities and the algebra of two hidden histories with identical measurements. Exact numerical design checks are separate.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
