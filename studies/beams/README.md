# Sharp projection, beam concentration and memory bounds at fixed radiation energy and duration

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/beams.pdf) · [Review](review.md) · [Lean](../../formal/Beams.lean)

Under a balance condition linking gravitational energy to permanent shear, a pulse lasting one rest-energy time can put at most 64.615% of its energy into two opposite caps covering 1% of the sky. Smooth pulses approach this limit. At very short durations a different, smooth pattern can leave more memory than the most directional pulse.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py beams` and `lean formal/Beams.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Integer bounds enclose the optimum for 1% coverage between 0.64614508 and 0.64614509. A separate calculation checks the two threshold formulas at 100 widths and solves the paired differential equations at ten settings.

These results concern radiation data and a balance equation in a fixed rest frame. The application to strong spatial decay uses the specified charts of the December preprint. Existence of global vacuum spacetimes for the optimizing pulses remains open.

Eighteen proofs check the adjoint and positivity calculations, pulse corrections and the algebra of the threshold for full concentration. They leave the analytic arguments and interval code to separate checks.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
