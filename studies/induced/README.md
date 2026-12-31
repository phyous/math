# A convolution endpoint theorem with analytic weight and a uniqueness condition for complex laser pulses

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/induced.pdf) · [Review](review.md) · [Lean](../../formal/Induced.lean)

An ultrashort laser pulse can be measured by mixing it with itself. We give a condition on the apparatus under which the full complex signal fixes the pulse up to its sign. It follows from a theorem we prove on convolutions with an analytic weight.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py induced` and `lean formal/Induced.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

A polynomial response that is nonzero almost everywhere gives identical signals for two different pulses in 39 test slices. In the wave model, inputs that differ up to 0.6 and reach 1 give signals that differ up to 1.6. Balfagon’s code tests the same edges and finds the same constant.

The pulse result needs a known analytic response and the full complex signal, amplitude and phase. Measuring only the intensity is not covered. The gravitational-wave result assumes an ideal radiation era, a compact spectrum and exact data. Neither application promises stability in noise.

Checks the geometric factor, the difference of two spectra, the edge substitutions and the optical sign symmetries. The weighted convolution theorem is proved in the paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
