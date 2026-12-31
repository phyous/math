# An analytic convolution endpoint theorem for primordial wave spectra and complex laser pulses

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/induced.pdf) · [Review](review.md) · [Lean](../../formal/Induced.lean)

In an ideal early-universe model, just the upper half of the gravitational-wave frequency range determines the whole pattern of fluctuations that made the waves. Yet very different inputs can produce signals almost impossible to tell apart.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py induced` and `lean formal/Induced.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

For two inputs differing up to 0.6 with shared cutoff 1, direct integration puts the edge of disagreement at 1.6. With 96 input oscillations the largest difference at eleven output frequencies is about four ten-billionths in normalized units.

An ideal radiation-era model with a compact spectrum and exact upper-band data. The optical result uses a known analytic response and complex measurements. Neither application promises stability in noise.

Checks the geometric factor, the difference of two spectra, the edge substitutions and the optical sign symmetries. The weighted convolution theorem is proved in the paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
